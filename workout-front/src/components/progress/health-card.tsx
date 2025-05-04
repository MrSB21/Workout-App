import { Label } from '@/components/ui/label';
import { Dumbbell, Ruler, HeartPulse } from 'lucide-react';

interface HealthCardProps {
  height: number;
  weight: number;
  bmi: number;
}

export function HealthCard({ height, weight, bmi }: HealthCardProps) {
  const bmiColor =
    bmi < 18.5
      ? 'text-yellow-400'
      : bmi <= 24.9
        ? 'text-green-400'
        : 'text-red-400';

  return (
    <div className="bg-muted p-7 rounded-xl shadow-md w-full max-w-6xl mx-auto">
      <h2 className="text-xl font-semibold text-start mb-4">Health Overview</h2>

      <div className="grid grid-cols-1 sm:grid-cols-3 gap-23">
        {/* Height */}
        <div className="flex flex-col items-start">
          <div className="flex items-center gap-2 text-muted-foreground">
            <Ruler className="h-4 w-4" />
            <Label>Height</Label>
          </div>
          <div className="text-lg font-bold text-foreground mt-1">
            {height} cm
          </div>
        </div>

        {/* Weight */}
        <div className="flex flex-col items-start">
          <div className="flex items-center gap-2 text-muted-foreground">
            <Dumbbell className="h-4 w-4" />
            <Label>Weight</Label>
          </div>
          <div className="text-lg font-bold text-foreground mt-1">
            {weight} kg
          </div>
        </div>

        {/* BMI */}
        <div className="flex flex-col items-start">
          <div className="flex items-center gap-2 text-muted-foreground">
            <HeartPulse className="h-4 w-4" />
            <Label>BMI</Label>
          </div>
          <div className={`text-lg font-bold mt-1 ${bmiColor}`}>{bmi}</div>
        </div>
      </div>
    </div>
  );
}
