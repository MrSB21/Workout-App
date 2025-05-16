import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { useState } from 'react';
import { axiosClient } from '@/axiosClient';
import { HealthCard } from '@/components/progress/health-card';
import { ProgressChart } from '@/components/progress/progress-chart';
import { UpdateRecordModal } from '@/components/progress/update-record-model';
import {
  Card,
  CardContent,
  CardHeader,
  CardTitle,
  CardDescription,
} from '@/components/ui/card';

export default function ProgressPage() {
  const client = axiosClient('PROGRESS');
  const queryClient = useQueryClient();

  const userDetails = queryClient.getQueryData(['userDetails']);
  const userId = userDetails?.id;

  const {
    data: healthData,
    isLoading,
    refetch,
  } = useQuery({
    queryKey: ['health', userId],
    queryFn: async () => {
      if (!userId) return null;
      const res = await client.get(`health/health/${userId}`);
      return res.data.metrics;
    },
    enabled: !!userId,
    staleTime: 5 * 60 * 1000,
  });

  const {
    data: progressData,
    isLoading: isProgressLoading,
  } = useQuery({
    queryKey: ['userProgress', userId],
    queryFn: async () => {
      if (!userId) return null;
      const res = await client.get(`health/user-progress/${userId}?period=week`);
      return res.data; // contains { calories: [...], weight: [...], workout: [...] }
    },
    enabled: !!userId,
    staleTime: 5 * 60 * 1000,
  });

  const createHealthRecord = useMutation({
    mutationFn: async (data: { user_id: string; height?: number; weight?: number }) => {
      const response = await client.post('/health/health', data);
      return response.data;
    },
    onSuccess: () => {
      refetch();
    },
    onError: (error) => {
      console.error('Failed to create health record:', error);
    },
  });

  const handleSubmit = ({ height, weight }: { height?: number; weight?: number }) => {
    if (!userId) return;
    createHealthRecord.mutate({ user_id:userId, height, weight });
  };

  return (
    <div className="p-6 space-y-6">
      <div className="flex items-center justify-between">
        <h1 className="text-3xl font-bold text-left">Health & Progress</h1>
        <UpdateRecordModal currentData={{height: healthData?.height, weight: healthData?.weight}} onSubmit={handleSubmit}  />
      </div>

      {!isLoading && !healthData ? (
        <Card className="bg-background border-dashed border-2 border-primary shadow-sm">
          <CardHeader className="text-center">
            <CardTitle className="text-xl font-semibold text-primary">
              No Health Record Found
            </CardTitle>
            <CardDescription className="text-sm text-muted-foreground">
              Let's get you started by adding your first health entry.
            </CardDescription>
          </CardHeader>

          <CardContent className="flex flex-col items-center justify-center space-y-4">
            <p className="text-center text-sm text-muted-foreground">
              Your progress begins with a simple step — log your weight or height now.
            </p>
            <UpdateRecordModal currentData={healthData} onSubmit={handleSubmit} />
          </CardContent>
        </Card>
      ) : (
        <>
          <HealthCard
            height={healthData?.height ?? 170}
            weight={healthData?.weight ?? 65}
            bmi={healthData?.bmi ?? 22.5}
          />
          <ProgressChart progressData={progressData} isLoading={isProgressLoading} />
        </>
      )}
    </div>
  );
}