import { useEffect, useState } from 'react';
import { Button } from '@/components/ui/button';
import {
  Card,
  CardContent,
  CardHeader,
  CardTitle,
  CardDescription,
} from '@/components/ui/card';
import { Label } from '@/components/ui/label';
import { axiosClient } from '@/axiosClient';
import { useNavigate } from 'react-router-dom';
import { useQueryClient } from '@tanstack/react-query';
import { motion } from 'framer-motion';
import { Dumbbell, Flame, Repeat } from 'lucide-react';
import { Dialog, DialogContent, DialogHeader, DialogTitle, DialogFooter } from '@/components/ui/dialog';

const steps = ['Goals', 'Generate Plan'];

const goals = [
  { label: 'Build Muscle', value: 'Muscle Gain', icon: <Dumbbell className="w-6 h-6" /> },
  { label: 'Lose Weight', value: 'Weight Loss', icon: <Flame className="w-6 h-6" /> },
  { label: 'Body Recomposition', value: 'Body Recomposition', icon: <Repeat className="w-6 h-6" /> },
];

function NewWorkoutPage() {
  const [step, setStep] = useState(0);
  const [userData, setUserData] = useState({ fitnessGoal: '' });
  const [plan, setPlan] = useState(null);
  const [loading, setLoading] = useState(false);
  const [showHealthModal, setShowHealthModal] = useState(false);

  const navigate = useNavigate();
  const queryClient = useQueryClient();
  const userDetails = queryClient.getQueryData(['userDetails']);
  const userId = userDetails?.id;

  const client = axiosClient('WORKOUT');
  const healthClient = axiosClient('PROGRESS');

  useEffect(() => {
    if (!userId) return;

    healthClient
      .get(`health/health/${userId}`).then((res) => {
        if (!res.data.metrics) {
          setShowHealthModal(true);
        }
      })
  }, [userId]);

  const handleNext = async () => {
    if (step === steps.length - 1) {
      setLoading(true);
      try {
        const res = await client.post(`workouts/goal?user_id=${userId}`, {
          goal: userData.fitnessGoal,
        });
        navigate(`/dashboard/workouts/${res.data.id}`);
      } catch (err) {
        console.error('Error generating plan:', err);
      } finally {
        setLoading(false);
      }
    } else {
      setStep(step + 1);
    }
  };

  const handleBack = () => setStep(step - 1);

  const handleHealthRedirect = () => {
    setShowHealthModal(false);
    navigate('/dashboard/progress');
  };

  return (
    <>
      {/* Health Data Modal */}
      <Dialog open={showHealthModal} onOpenChange={() => handleHealthRedirect()}>
        <DialogContent className='bg-white dark:bg-zinc-900'>
          <DialogHeader>
            <DialogTitle>Health Data Needed</DialogTitle>
          </DialogHeader>
          <p className="text-muted-foreground mb-4">
            To create a personalized workout plan, please add your health information first.
          </p>
          <DialogFooter>
            <Button onClick={handleHealthRedirect}>Go to Health Page</Button>
          </DialogFooter>
        </DialogContent>
      </Dialog>

      <div className="max-w-xl mx-auto p-6">
        <h1 className="text-3xl font-bold mb-2 text-center">Create Your Workout Plan</h1>
        <p className="text-muted-foreground text-center mb-6">Personalized to your fitness goal</p>

        {/* Step Indicators */}
        <div className="flex items-center justify-center mb-6 gap-3">
          {steps.map((_, index) => (
            <div
              key={index}
              className={`w-3 h-3 rounded-full transition-all ${
                step === index ? 'bg-primary scale-110' : 'bg-muted-foreground/30'
              }`}
            />
          ))}
        </div>

        <Card>
          <motion.div
            key={step}
            initial={{ opacity: 0, y: 10 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.3 }}
          >
            <CardContent className="p-6">
              {/* Step 1: Select Goal */}
              {step === 0 && (
                <>
                  <Label className="mb-2 block text-sm font-medium">
                    Choose Your Fitness Goal
                  </Label>
                  <div className="grid grid-cols-1 sm:grid-cols-2 gap-4 mt-2">
                    {goals.map((goal) => (
                      <div
                        key={goal.value}
                        onClick={() =>
                          setUserData((prev) => ({ ...prev, fitnessGoal: goal.value }))
                        }
                        className={`cursor-pointer p-5 rounded-xl text-center border transition-all space-y-2 ${
                          userData.fitnessGoal === goal.value
                            ? 'bg-accent text-accent-foreground font-medium shadow'
                            : 'bg-muted hover:bg-muted/80'
                        }`}
                      >
                        <div className="flex justify-center text-primary">{goal.icon}</div>
                        <p>{goal.label}</p>
                      </div>
                    ))}
                  </div>
                </>
              )}

              {/* Step 2: Generate Plan */}
              {step === 1 && (
                <div className="mt-2">
                  {loading ? (
                    <p className="text-muted-foreground text-center">⏳ Generating plan...</p>
                  ) : plan ? (
                    <div className="bg-muted p-4 rounded-xl whitespace-pre-wrap text-sm max-h-64 overflow-auto">
                      {JSON.stringify(plan, null, 2)}
                    </div>
                  ) : (
                    <p className="text-muted-foreground text-center">
                      Click "Generate" to create your personalized workout plan.
                    </p>
                  )}
                </div>
              )}

              {/* Navigation Buttons */}
              <div className="flex justify-between mt-8">
                <Button variant="outline" onClick={handleBack} disabled={step === 0}>
                  Back
                </Button>
                <Button
                  onClick={handleNext}
                  disabled={step === 0 && !userData.fitnessGoal}
                >
                  {step === steps.length - 1 ? 'Generate Plan' : 'Next'}
                </Button>
              </div>
            </CardContent>
          </motion.div>
        </Card>
      </div>
    </>
  );
}

export { NewWorkoutPage };