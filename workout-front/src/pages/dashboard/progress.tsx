import { HealthCard } from '@/components/progress/health-card';
import { ProgressChart } from '@/components/progress/progress-chart';
import { UpdateRecordModal } from '@/components/progress/update-record-model';
import {
  Dialog,
} from "@/components/ui/dialog"


export default function ProgressPage() {
  return (
    <div className="p-6 space-y-6">
      <div className='flex items-center justify-between'>
        <h1 className="text-3xl font-bold text-left">Health & Progress</h1>
        <Dialog>
          <UpdateRecordModal onSubmit={()=> console.log("hello")} />
        </Dialog>
      </div>

      {/*Health Summary Card */}
      <HealthCard height={170} weight={65} bmi={22.5} />

      {/*ProgressChart will be added later */}
      {<ProgressChart />}
    </div>
  );
}
