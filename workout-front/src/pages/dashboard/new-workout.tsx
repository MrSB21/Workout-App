import { useState } from 'react';
import { Button } from '@/components/ui/button';
import { Card, CardContent } from '@/components/ui/card';
import { Input } from '@/components/ui/input';
import { Label } from '@/components/ui/label';
import { motion } from 'framer-motion';
import { axiosClient } from '@/axiosClient';
import { useNavigate } from 'react-router-dom';
import { Goal } from 'lucide-react';
import { QueryClient, useQueryClient } from '@tanstack/react-query';

const steps = ['Goals', 'Generate Plan'];

function NewWorkoutPage() {
  const [step, setStep] = useState(0);
  const [userData, setUserData] = useState({
    fitnessGoal: '',
  });
  const [plan, setPlan] = useState(null);
  const [loading, setLoading] = useState(false);
  const navigate = useNavigate();

  const queryClient = useQueryClient();

  const userDetails = queryClient.getQueryData(['userDetails']);
  console.log(userDetails);

  const userId = userDetails?.id;

  const client = axiosClient('WORKOUT');

  const handleChange = (field) => (e) => {
    setUserData({ ...userData, [field]: e.target.value });
  };

  const handleNext = async () => {
    if (step === steps.length - 1) {
      setLoading(true);
      const res = client
        .post(`workouts/goal?user_id=${userId}`, {
          goal: userData.fitnessGoal,
        })
        .then((dt) => {
          navigate(`/dashboard/workouts/${dt.data.id}`);
        });
      const data = await res.json();
      setPlan(data);
      setLoading(false);
    } else {
      setStep(step + 1);
    }
  };

  const handleBack = () => {
    setStep(step - 1);
  };

  return (
    <div className="max-w-xl mx-auto p-4">
      <h1 className="text-2xl font-bold mb-4">Create Your Workout Plan</h1>
      <Card>
        <CardContent className="p-6">
          {step === 0 && (
            <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }}>
              <Label className="mb-2 block">Choose Your Fitness Goal</Label>
              <div className="grid grid-cols-2 gap-4">
                {[
                  { label: 'Build Muscle', value: 'Muscle Gain' },
                  { label: 'Lose Weight', value: 'Weight Loss' },
                  { label: 'Body Recomposition', value: 'Body Recomposition' },
                ].map((goal) => (
                  <div
                    key={goal.value}
                    onClick={() =>
                      setUserData((prev) => ({
                        ...prev,
                        fitnessGoal: goal.value,
                      }))
                    }
                    className={`cursor-pointer p-6 rounded-2xl text-center border transition-colors ${
                      userData.fitnessGoal === goal.value
                        ? 'bg-accent font-medium text-accent-foreground'
                        : 'bg-muted hover:bg-muted/80'
                    }`}
                  >
                    {goal.label}
                  </div>
                ))}
              </div>
            </motion.div>
          )}

          {step === 1 && (
            <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }}>
              {loading ? (
                <p>Generating plan...</p>
              ) : plan ? (
                <pre className="bg-muted p-4 rounded-xl whitespace-pre-wrap">
                  {JSON.stringify(plan, null, 2)}
                </pre>
              ) : (
                <p>Click next to generate your plan.</p>
              )}
            </motion.div>
          )}

          <div className="flex justify-between mt-6">
            <Button
              className="cursor-pointer"
              onClick={handleBack}
              disabled={step === 0}
            >
              Back
            </Button>
            <Button className="cursor-pointer" onClick={handleNext}>
              {step === steps.length - 1 ? 'Generate' : 'Next'}
            </Button>
          </div>
        </CardContent>
      </Card>
    </div>
  );
}

export { NewWorkoutPage };
