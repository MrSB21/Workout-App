import { useState } from "react";
import {
  Dialog,
  DialogContent,
  DialogDescription,
  DialogHeader,
  DialogTitle,
  DialogTrigger,
} from "@/components/ui/dialog";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";

interface Props {
  onSubmit: (data: { weight?: number; height?: number }) => void;
  currentData?: {
    weight?: number;
    height?: number;
  };
}

function UpdateRecordModal({ onSubmit, currentData }: Props) {
  const [weight, setWeight] = useState<number | undefined>(currentData?.weight);
  const [height, setHeight] = useState<number | undefined>(currentData?.height);

  const handleSubmit = () => {
    onSubmit({
      weight: weight ? Number(weight) : undefined,
      height: height ? Number(height) : undefined,
    });
  };

  const isDisabled = (weight === undefined || weight === 0) && (height === undefined || height === 0);

  return (
    <Dialog>
      <DialogTrigger asChild>
        <Button variant="default">Update Health Record</Button>
      </DialogTrigger>

      <DialogContent className="bg-white dark:bg-zinc-900">
        <DialogHeader>
          <DialogTitle>Update Health Record</DialogTitle>
          <DialogDescription>
            Please enter your updated weight or height below. You can leave one field blank if it hasn't changed.
          </DialogDescription>
        </DialogHeader>

        <div className="space-y-4">
          <div>
            <label htmlFor="weight" className="block text-sm font-medium">
              Weight (kg)
            </label>
            <Input
              id="weight"
              type="number"
              value={weight ?? ""}
              onChange={(e) => setWeight(Number(e.target.value))}
              placeholder="Enter new weight"
              className="mt-1"
            />
          </div>

          <div>
            <label htmlFor="height" className="block text-sm font-medium">
              Height (cm)
            </label>
            <Input
              id="height"
              type="number"
              value={height ?? ""}
              onChange={(e) => setHeight(Number(e.target.value))}
              placeholder="Enter new height"
              className="mt-1"
            />
          </div>

          <Button className="w-full" onClick={handleSubmit} disabled={isDisabled}>
            Save Changes
          </Button>
        </div>
      </DialogContent>
    </Dialog>
  );
}

export { UpdateRecordModal };