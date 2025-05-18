import { Button } from '@/components/ui/button';
import { useQuery } from '@tanstack/react-query';
import { axiosClient } from '@/axiosClient';
import { useNavigate } from 'react-router-dom';
import { useQueryClient } from '@tanstack/react-query';
import { Card, CardHeader, CardTitle, CardContent } from '@/components/ui/card';
import { Skeleton } from '@/components/ui/skeleton';
import { LineChart, Line, XAxis, YAxis, Tooltip, ResponsiveContainer } from 'recharts';
import { Flame, Dumbbell, Scale, PlayCircle, BarChart, Clock } from 'lucide-react';
import { useEffect, useState } from 'react';

function DashboardPage() {
  const workoutClient = axiosClient('WORKOUT');
  const progressClient = axiosClient('PROGRESS');
  const queryClient = useQueryClient();
  const navigate = useNavigate();

  const userDetails = queryClient.getQueryData(['userDetails']);
  const userId = userDetails?.id;

  const { data: workouts } = useQuery({
    queryKey: ['workouts', userId],
    queryFn: async () => {
      const response = await workoutClient.get(`workouts/?user_id=${userId}&skip=0&limit=100`);
      return response.data;
    },
    staleTime: 1000 * 60 * 5,
    enabled: !!userId,
  });

  const { data: progressData, isLoading: isProgressLoading } = useQuery({
    queryKey: ['userProgress', userId],
    queryFn: async () => {
      if (!userId) return null;
      const res = await progressClient.get(`health/user-progress/${userId}?period=week`);
      return res.data;
    },
    enabled: !!userId,
    staleTime: 5 * 60 * 1000,
  });

  const latestWorkout = workouts?.[0];
  const isUserLoading = !userDetails;

  const [currentTime, setCurrentTime] = useState(() =>
    new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })
  );

  useEffect(() => {
    const interval = setInterval(() => {
      setCurrentTime(new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }));
    }, 60 * 1000); // update every minute
    return () => clearInterval(interval);
  }, []);

  return (
    <div className="p-6 space-y-6">
      {/* Header + Clock */}
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between space-y-4 sm:space-y-0">
        <div className="space-y-1">
          {isUserLoading ? (
            <div className="space-y-2">
              <Skeleton className="h-8 w-48" />
              <Skeleton className="h-4 w-64" />
            </div>
          ) : (
            <>
              <h1 className="text-3xl font-bold">Hello, {userDetails?.name || 'Athlete'} 👋</h1>
              <p className="text-muted-foreground text-sm">You're doing amazing — keep it up!</p>
            </>
          )}
        </div>

        <div className="flex items-center gap-2 text-muted-foreground text-sm">
          <Clock className="w-4 h-4" />
          <span className="font-medium">{currentTime}</span>
        </div>
      </div>

      {/* Summary Cards */}
      <div className="grid grid-cols-1 sm:grid-cols-3 gap-4">
        <Card>
          <CardHeader className="flex flex-row items-center justify-between">
            <CardTitle className="text-base font-medium">Calories Burned</CardTitle>
            <Flame className="w-5 h-5 text-orange-500" />
          </CardHeader>
          <CardContent>
            <div className="space-y-1">
              <p className="text-3xl font-semibold">
                {progressData?.data.calories?.reduce((sum, e) => sum + e.value, 0) || 0} kcal
              </p>
              <p className="text-sm text-muted-foreground">burned this week</p>
            </div>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="flex flex-row items-center justify-between">
            <CardTitle className="text-base font-medium">Workouts</CardTitle>
            <Dumbbell className="w-5 h-5 text-blue-500" />
          </CardHeader>
          <CardContent>
            <div className="space-y-1">
              <p className="text-3xl font-semibold">{progressData?.data.workout?.reduce((sum, e) => sum + e.value, 0) || 0}</p>
              <p className="text-sm text-muted-foreground">completed this week</p>
            </div>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="flex flex-row items-center justify-between">
            <CardTitle className="text-base font-medium">Weight Change</CardTitle>
            <Scale className="w-5 h-5 text-green-500" />
          </CardHeader>
          <CardContent>
            <div className="space-y-1">
              <p className="text-3xl font-semibold">
                {(progressData?.data.weight?.slice(-1)[0]?.value || 0) -
                  (progressData?.data.weight?.[0]?.value || 0)}{' '}
                kg
              </p>
              <p className="text-sm text-muted-foreground">since start of week</p>
            </div>
          </CardContent>
        </Card>
      </div>

      {/* Weekly Progress Chart */}
      <Card>
        <CardHeader className="flex items-center justify-between">
          <CardTitle className="text-base font-medium">Weekly Progress</CardTitle>
        </CardHeader>
        <CardContent className="h-64">
          {isProgressLoading ? (
            <Skeleton className="w-full h-full" />
          ) : (
            <ResponsiveContainer width="100%" height="100%">
              <LineChart
                data={
                  progressData?.data?.calories?.map((entry, i) => {
                    let label = `Day ${i + 1}`;
                    const date = new Date(entry.date);
                    if (!isNaN(date.getTime())) {
                      label = `${date.toLocaleDateString('en-GB', {
                        weekday: 'short',
                      })} (${date.getDate()} ${date.toLocaleDateString('en-GB', {
                        month: 'short',
                      })})`;
                    }
                    return {
                      day: label,
                      calories: entry.value,
                      workouts: progressData?.data?.workout?.[i]?.value || 0,
                    };
                  }) || []
                }
              >
                <XAxis dataKey="day" />
                <YAxis />
                <Tooltip />
                <Line type="monotone" dataKey="calories" stroke="#fb923c" />
                <Line type="monotone" dataKey="workouts" stroke="#3b82f6" />
              </LineChart>
            </ResponsiveContainer>
          )}
        </CardContent>
      </Card>

      {/* Latest Workout Plan */}
      {latestWorkout && (
        <Card>
          <CardHeader>
            <CardTitle className="text-lg font-semibold">Your Latest Workout Plan</CardTitle>
          </CardHeader>
          <CardContent className="flex flex-col sm:flex-row justify-between sm:items-center gap-4">
            <div>
              <h3 className="text-xl font-bold">{latestWorkout.name}</h3>
              <p className="text-muted-foreground">{latestWorkout.description}</p>
            </div>
            <Button onClick={() => navigate(`/dashboard/workouts/${latestWorkout.id}`)}>
              <PlayCircle className="w-4 h-4 mr-2" />
              Start Workout
            </Button>
          </CardContent>
        </Card>
      )}

      {/* Quick Actions */}
      <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
        <Button
          variant="outline"
          className="w-full justify-start"
          onClick={() => navigate('/dashboard/new-workout')}
        >
          <PlayCircle className="w-4 h-4 mr-2" /> New Workout
        </Button>
        <Button
          variant="outline"
          className="w-full justify-start"
          onClick={() => navigate('/dashboard/progress')}
        >
          <BarChart className="w-4 h-4 mr-2" /> Full Progress
        </Button>
      </div>
    </div>
  );
}

export { DashboardPage };