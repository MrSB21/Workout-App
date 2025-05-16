import { axiosClient } from '@/axiosClient';
import { useQuery, useQueryClient } from '@tanstack/react-query';
import {
  Card,
  CardContent,
  CardHeader,
  CardTitle,
  CardDescription,
} from '@/components/ui/card';
import { Skeleton } from '@/components/ui/skeleton';
import { Button } from '@/components/ui/button';
import { useNavigate } from 'react-router-dom';
import { useEffect } from 'react';
import { Dumbbell, Clock, Target } from 'lucide-react';

function WorkoutsPage() {
  const client = axiosClient('WORKOUT');
  const queryClient = useQueryClient();
  const navigate = useNavigate();

  const userDetails = queryClient.getQueryData(['userDetails']);
  const userId = userDetails?.id;

  const {
    data: workouts,
    isLoading,
    error,
  } = useQuery({
    queryKey: ['workouts', userId],
    queryFn: async () => {
      const response = await client.get(
        `workouts/?user_id=${userId}&skip=0&limit=100`
      );
      return response.data;
    },
    staleTime: 1000 * 60 * 5,
    enabled: !!userId,
  });

  useEffect(() => {
    if (workouts) {
      queryClient.setQueryData(['workouts', userId], workouts);
    }
  }, [workouts, queryClient]);

  if (isLoading) {
    return (
      <div className="grid gap-4 p-6">
        {[...Array(2)].map((_, i) => (
          <Skeleton key={i} className="h-32 w-full rounded-2xl" />
        ))}
      </div>
    );
  }

  if (error) {
    return <div className="text-red-500 p-6">Failed to load workouts</div>;
  }

  if (!workouts || workouts.length === 0) {
    return (
      <div className="p-6">
        <Card className="bg-muted border-dashed border-2 border-primary shadow-sm">
          <CardHeader className="text-center">
            <CardTitle className="text-2xl font-bold text-primary">
              No Workouts Yet
            </CardTitle>
            <CardDescription className="text-sm text-muted-foreground mt-2">
              Start building your fitness routine today.
            </CardDescription>
          </CardHeader>
          <CardContent className="flex flex-col items-center justify-center space-y-4">
            <p className="text-center text-sm text-muted-foreground">
              You haven’t created any workouts yet. Let’s get you started.
            </p>
            <Button onClick={() => navigate('/dashboard/new-workout')}>
              + Create Workout
            </Button>
          </CardContent>
        </Card>
      </div>
    );
  }

  return (
    <div className="p-6">
      <div className="grid gap-6 md:grid-cols-2 lg:grid-cols-3">
        {workouts.map((workout: any) => (
          <Card
            key={workout.id}
            onClick={() => navigate(`/dashboard/workouts/${workout.id}`)}
            className="hover:shadow-md transition-shadow duration-200 cursor-pointer border border-border rounded-2xl"
          >
            <CardHeader>
              <CardTitle className="text-xl font-semibold flex items-center gap-2">
                <Dumbbell className="w-5 h-5 text-primary" />
                {workout.name}
              </CardTitle>
              <CardDescription>
                {workout.description || 'No description'}
              </CardDescription>
            </CardHeader>
            <CardContent className="space-y-2 mt-2">
              <div className="flex items-center gap-2 text-sm text-muted-foreground">
                <Clock className="w-4 h-4" />
                Duration: {workout.duration_minutes} mins
              </div>
              <div className="flex items-center gap-2 text-sm text-muted-foreground">
                <Target className="w-4 h-4" />
                Goal: {workout.goal}
              </div>
            </CardContent>
          </Card>
        ))}
      </div>
    </div>
  );
}

export { WorkoutsPage };