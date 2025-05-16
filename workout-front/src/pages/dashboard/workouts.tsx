import { axiosClient } from '@/axiosClient';
import { useQuery, useQueryClient } from '@tanstack/react-query';
import { Card, CardContent, CardHeader, CardTitle, CardDescription } from '@/components/ui/card';
import { Skeleton } from '@/components/ui/skeleton';
import { Button } from '@/components/ui/button';
import { useNavigate } from 'react-router-dom';
import { useEffect } from 'react';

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
      <div className="grid gap-4 p-4">
        {[...Array(2)].map((_, i) => (
          <Skeleton key={i} className="h-24 w-full rounded-xl" />
        ))}
      </div>
    );
  }

  if (error) {
    return <div className="text-red-500 p-4">Failed to load workouts</div>;
  }

  if (!workouts || workouts.length === 0) {
    return (
      <div className="p-4">
        <Card className="bg-background border-dashed border-2 border-primary shadow-sm">
          <CardHeader className="text-center">
            <CardTitle className="text-xl font-semibold text-primary">
              No Workouts Yet
            </CardTitle>
            <CardDescription className="text-sm text-muted-foreground">
              Start building your fitness routine today.
            </CardDescription>
          </CardHeader>
          <CardContent className="flex flex-col items-center justify-center space-y-4">
            <p className="text-center text-sm text-muted-foreground">
              You haven't created any workouts yet.
            </p>
            <Button onClick={() => navigate('/dashboard/new-workout')}>
              Create Workout
            </Button>
          </CardContent>
        </Card>
      </div>
    );
  }

  return (
    <div className="grid gap-4 p-4">
      {workouts.map((workout: any) => (
        <Card
          key={workout.id}
          className="cursor-pointer"
          onClick={() => navigate(`/dashboard/workouts/${workout.id}`)}
        >
          <CardHeader>
            <CardTitle>{workout.name}</CardTitle>
          </CardHeader>
          <CardContent>
            <p className="text-sm text-muted-foreground">
              {workout.description || 'No description'}
            </p>
            <p className="text-sm mt-1">
              Duration: {workout.duration_minutes} mins
            </p>
            <p className="text-sm">Goal: {workout.goal}</p>
          </CardContent>
        </Card>
      ))}
    </div>
  );
}

export { WorkoutsPage };