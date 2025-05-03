import { HealthCard } from '@/components/progress/health-card';
import { ProgressChart } from '@/components/progress/progress-chart';

export default function ProgressPage() {
  return (
    <div className="p-6 space-y-6">
      <h1 className="text-3xl font-bold text-left">Health & Progress</h1>

      {/*Health Summary Card */}
      <HealthCard height={170} weight={65} bmi={22.5} />

      {/*ProgressChart will be added later */}
      {<ProgressChart />}
    </div>
  );
}
