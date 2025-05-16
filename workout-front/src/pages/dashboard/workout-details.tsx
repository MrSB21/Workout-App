import { useParams } from 'react-router-dom';
import { axiosClient } from '@/axiosClient';
import { useQuery } from '@tanstack/react-query';
import {
  Accordion,
  AccordionItem,
  AccordionTrigger,
  AccordionContent,
} from '@/components/ui/accordion';
import { Checkbox } from '@/components/ui/checkbox';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { Button } from '@/components/ui/button';
import { Progress } from '@/components/ui/progress';
import { Skeleton } from '@/components/ui/skeleton';
import { useEffect, useState } from 'react';
import { motion } from 'framer-motion';
import Confetti from 'react-confetti';
import { Clock, Target, CheckCircle } from 'lucide-react';

function getYouTubeEmbedUrl(url: string) {
  try {
    const parsed = new URL(url);
    if (parsed.hostname.includes('youtu.be')) {
      return `https://www.youtube.com/embed/${parsed.pathname.slice(1)}`;
    }
    if (parsed.pathname.startsWith('/watch')) {
      return `https://www.youtube.com/embed/${parsed.searchParams.get('v')}`;
    }
    if (parsed.pathname.startsWith('/shorts')) {
      return `https://www.youtube.com/embed/${parsed.pathname.split('/')[2]}`;
    }
    return url;
  } catch {
    return url;
  }
}

function WorkoutDetails() {
  const { id } = useParams();
  const workoutClient = axiosClient('WORKOUT');
  const progressClient = axiosClient('PROGRESS');

  const { data: userDetails } = useQuery({ queryKey: ['userDetails'] });

  const { data: workout, isLoading } = useQuery({
    queryKey: ['workoutDetails', id],
    queryFn: async () => {
      const response = await workoutClient.get(
        `workouts/${id}?user_id=${userDetails!.id}`
      );
      return response.data;
    },
    enabled: !!userDetails?.id && !!id,
  });

  const [doneExerciseIds, setDoneExerciseIds] = useState<number[]>([]);
  const [started, setStarted] = useState(false);
  const [elapsedSeconds, setElapsedSeconds] = useState(0);
  const [videoLoading, setVideoLoading] = useState<Record<number, boolean>>({});
  const [showConfetti, setShowConfetti] = useState(false);

  const toggleDone = async (exerciseId: number) => {
    const isCurrentlyDone = doneExerciseIds.includes(exerciseId);
    const updatedIds = isCurrentlyDone
      ? doneExerciseIds.filter((id) => id !== exerciseId)
      : [...doneExerciseIds, exerciseId];
    setDoneExerciseIds(updatedIds);

    if (!isCurrentlyDone) {
      const exercise = workout?.exercises.find((ex: any) => ex.id === exerciseId);
      const caloriesValue = exercise?.calories_burned || exercise?.calories || 30;
      await progressClient.post('/health/progress', {
        user_id: userDetails?.id,
        type: 'calories',
        value: caloriesValue,
        unit: 'kcal',
      });

      if (updatedIds.length === workout?.exercises.length) {
        setShowConfetti(true);
        setTimeout(() => setShowConfetti(false), 3000);
      }
    }
  };

  useEffect(() => {
    let interval: NodeJS.Timeout;
    if (started) {
      interval = setInterval(() => {
        setElapsedSeconds((prev) => prev + 1);
      }, 1000);
    }
    return () => clearInterval(interval);
  }, [started]);

  if (isLoading || !workout) return <div className="p-6">Loading workout...</div>;

  const totalDurationSeconds = workout.duration_minutes * 60;
  const progressPercentage = totalDurationSeconds > 0
    ? Math.min((elapsedSeconds / totalDurationSeconds) * 100, 100)
    : 0;

  const completed = doneExerciseIds.length;
  const total = workout.exercises.length;

  const pendingExercises = workout.exercises.filter((e: any) => !doneExerciseIds.includes(e.id));
  const completedExercises = workout.exercises.filter((e: any) => doneExerciseIds.includes(e.id));
  const sortedExercises = [...pendingExercises, ...completedExercises];
  const dividerIndex = pendingExercises.length - 1;

  return (
    <div className="p-6 space-y-6 relative">
      {showConfetti && <Confetti />}

      {/* Workout Header */}
      <Card className="shadow-md border border-muted">
        <CardHeader>
          <CardTitle className="text-2xl font-bold">{workout.name}</CardTitle>
        </CardHeader>
        <CardContent className="space-y-2">
          <p className="text-muted-foreground">{workout.description}</p>
          <div className="text-sm space-y-1">
            <p className="flex items-center gap-2">
              <Clock className="w-4 h-4 text-muted-foreground" />
              Duration: {workout.duration_minutes} mins
            </p>
            <p className="flex items-center gap-2">
              <Target className="w-4 h-4 text-muted-foreground" />
              Goal: {workout.goal}
            </p>
            <p className="flex items-center gap-2">
              <CheckCircle className="w-4 h-4 text-muted-foreground" />
              Completed: {completed} of {total} exercises
            </p>
          </div>
          {!started ? (
            <Button className="mt-4" onClick={() => setStarted(true)}>
              Start Workout
            </Button>
          ) : (
            <div className="mt-4 space-y-2">
              <Progress value={progressPercentage} />
              <p className="text-sm text-muted-foreground">
                {Math.floor(elapsedSeconds / 60)}m {elapsedSeconds % 60}s / {workout.duration_minutes}m
              </p>
            </div>
          )}
        </CardContent>
      </Card>

      {/* Exercises */}
      <Accordion type="multiple" className="space-y-4">
        {sortedExercises.map((exercise: any, index: number) => (
          <motion.div
            key={exercise.id}
            initial={{ opacity: 0.6, y: 10 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.3 }}
          >
            <AccordionItem
              value={exercise.id.toString()}
              className={`border border-border rounded-xl shadow-sm overflow-hidden bg-background ${
                doneExerciseIds.includes(exercise.id) ? 'opacity-70' : ''
              }`}
            >
              <div
                className="flex items-center justify-between px-4 py-3 border-b cursor-pointer"
                onClick={(e) => {
                  if ((e.target as HTMLElement).tagName !== 'INPUT') {
                    const trigger = document.querySelector(
                      `[data-state][data-value="${exercise.id}"] button`
                    ) as HTMLElement;
                    trigger?.click();
                  }
                }}
              >
                <AccordionTrigger className="flex-1 text-base font-medium hover:no-underline">
                  {exercise.name}
                </AccordionTrigger>
                <div
                  onClick={(e) => e.stopPropagation()}
                  className="ml-4"
                >
                  <Checkbox
                    id={`exercise-${exercise.id}`}
                    checked={doneExerciseIds.includes(exercise.id)}
                    onCheckedChange={() => toggleDone(exercise.id)}
                  />
                </div>
              </div>

              <AccordionContent className="px-4 pb-4 space-y-3 text-sm">
                {exercise.description && (
                  <p><strong>Description:</strong> {exercise.description}</p>
                )}
                {exercise.muscle_group && (
                  <p><strong>Muscle Group:</strong> {exercise.muscle_group}</p>
                )}
                {exercise.difficulty && (
                  <p><strong>Difficulty:</strong> {exercise.difficulty}</p>
                )}
                {exercise.video_url && (
                  <div className="aspect-video mt-2 relative rounded-lg overflow-hidden">
                    {videoLoading[exercise.id] && (
                      <Skeleton className="absolute inset-0 h-full w-full z-0" />
                    )}
                    <iframe
                      className="w-full h-full relative z-10"
                      src={getYouTubeEmbedUrl(exercise.video_url)}
                      title={exercise.name}
                      allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture"
                      allowFullScreen
                      loading="lazy"
                      onLoad={() =>
                        setVideoLoading((prev) => ({
                          ...prev,
                          [exercise.id]: false,
                        }))
                      }
                      onLoadStart={() =>
                        setVideoLoading((prev) => ({
                          ...prev,
                          [exercise.id]: true,
                        }))
                      }
                    ></iframe>
                  </div>
                )}
              </AccordionContent>
            </AccordionItem>

            {/* Divider between pending and completed */}
            {index === dividerIndex && completedExercises.length > 0 && (
              <hr className="my-4 border-t border-dashed border-muted" />
            )}
          </motion.div>
        ))}
      </Accordion>
    </div>
  );
}

export { WorkoutDetails };