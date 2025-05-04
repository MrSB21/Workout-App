import { axiosClient } from '@/axiosClient';
import { useQuery, useQueryClient } from '@tanstack/react-query';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { Skeleton } from '@/components/ui/skeleton';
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
    staleTime: 1000 * 60 * 5, // 5 minutes
  });

  // Optionally keep latest data fresh in background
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

  return (
    <div className="grid gap-4 p-4">
      {workouts?.map((workout: any) => (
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
