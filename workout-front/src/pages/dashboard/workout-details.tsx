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
import { useEffect, useState } from 'react';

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

  const { data: userDetails } = useQuery({
    queryKey: ['userDetails'],
  });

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

  const toggleDone = async (exerciseId: number) => {
    const isCurrentlyDone = doneExerciseIds.includes(exerciseId);

    // Optimistically update the UI state
    setDoneExerciseIds((prev) =>
      isCurrentlyDone
        ? prev.filter((id) => id !== exerciseId) // Un-marking
        : [...prev, exerciseId] // Marking as done
    );

    // If marking as done (i.e., it was not done before this toggle)
    if (!isCurrentlyDone) {
      if (userDetails?.id && workout?.exercises) {
        const exercise = workout.exercises.find((ex: any) => ex.id === exerciseId);
        if (exercise) {
          // Attempt to get calories from exercise data, fallback to 30 as per cURL example
          const caloriesValue = exercise.calories_burned || exercise.calories || 30;

          try {
            await progressClient.post('/health/progress', {
              user_id: userDetails.id,
              type: 'calories',
              value: caloriesValue,
              unit: 'kcal',
            });
            console.log(`Successfully logged ${caloriesValue} kcal for exercise ${exerciseId}.`);
          } catch (error) {
            console.error('Failed to log progress for exercise:', exerciseId, error);
          }
        } else {
          console.warn(`Exercise with id ${exerciseId} not found in workout data. Cannot log calories.`);
        }
      } else {
        console.warn('User details or workout data not available. Cannot log calories.');
      }
    } else {
      console.log(`Exercise ${exerciseId} unmarked as done. No calorie adjustment performed.`);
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

  if (isLoading || !workout) return <div className="p-4">Loading...</div>;

  const totalDurationSeconds = workout.duration_minutes * 60;
  const progressPercentage = totalDurationSeconds > 0 
    ? Math.min((elapsedSeconds / totalDurationSeconds) * 100, 100)
    : 0;

  const sortedExercises = [
    ...workout.exercises.filter((e: any) => !doneExerciseIds.includes(e.id)),
    ...workout.exercises.filter((e: any) => doneExerciseIds.includes(e.id)),
  ];

  return (
    <div className="p-4 space-y-6">
      <Card>
        <CardHeader>
          <CardTitle>{workout.name}</CardTitle>
        </CardHeader>
        <CardContent>
          <p className="text-muted-foreground mb-2">{workout.description}</p>
          <p>Duration: {workout.duration_minutes} mins</p>
          <p>Goal: {workout.goal}</p>
          {!started ? (
            <Button className="mt-4" onClick={() => setStarted(true)}>
              Start Workout
            </Button>
          ) : (
            <div className="mt-4 space-y-2">
              <Progress value={progressPercentage} />
              <p className="text-sm text-muted-foreground">
                {Math.floor(elapsedSeconds / 60)}m {elapsedSeconds % 60}s /{' '}
                {workout.duration_minutes}m
              </p>
            </div>
          )}
        </CardContent>
      </Card>

      <Accordion type="multiple" className="space-y-2">
        {sortedExercises.map((exercise: any) => (
          <AccordionItem key={exercise.id} value={exercise.id.toString()}>
            <div className="flex items-center justify-between px-4 py-2"> {/* Added py-2 for better spacing */}
              <AccordionTrigger className="flex-1 cursor-pointer hover:no-underline"> {/* Removed default underline on hover */}
                {exercise.name}
              </AccordionTrigger>
              <Checkbox
                id={`exercise-${exercise.id}`} // Added id for accessibility
                className="ml-4 cursor-pointer"
                checked={doneExerciseIds.includes(exercise.id)}
                onCheckedChange={() => toggleDone(exercise.id)} 
              />
            </div>

            <AccordionContent className="px-4 pb-4 space-y-2 text-sm">
              {exercise.description && (
                <p>
                  <strong>Description:</strong> {exercise.description}
                </p>
              )}
              {exercise.muscle_group && (
                <p>
                  <strong>Muscle Group:</strong> {exercise.muscle_group}
                </p>
              )}
              {exercise.difficulty && (
                <p>
                  <strong>Difficulty:</strong> {exercise.difficulty}
                </p>
              )}
              {exercise.video_url && (
                <div className="aspect-video mt-2">
                  <iframe
                    className="w-full h-full rounded-xl"
                    src={getYouTubeEmbedUrl(exercise.video_url)}
                    title={exercise.name}
                    allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture"
                    allowFullScreen
                  ></iframe>
                </div>
              )}
            </AccordionContent>
          </AccordionItem>
        ))}
      </Accordion>
    </div>
  );
}

export { WorkoutDetails };