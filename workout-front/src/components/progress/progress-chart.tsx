'use client';

import { Flame, Dumbbell, TrendingUp } from 'lucide-react';
import {
  Area,
  AreaChart,
  Bar,
  BarChart,
  CartesianGrid,
  Line,
  LineChart,
  XAxis,
} from 'recharts';

import {
  Card,
  CardContent,
  CardDescription,
  CardFooter,
  CardHeader,
  CardTitle,
} from '@/components/ui/card';
import {
  ChartContainer,
  ChartTooltip,
  ChartTooltipContent,
  type ChartConfig,
} from '@/components/ui/chart';


function renameValueKey(
  data: { date: string; value: number }[] = [],
  newKey: string
) {
  return data.map(({ date, value }) => ({
    date,
    [newKey]: value,
  }));
}

const chartConfig = {
  weight: {
    label: 'Weight (kg)',
    color: 'hsl(var(--chart-1))',
  },
  calories: {
    label: 'Calories Burned',
    color: 'hsl(var(--chart-2))',
  },
  minutes: {
    label: 'Workout Time (min)',
    color: 'hsl(var(--chart-3))',
  },
} satisfies ChartConfig;

interface Props {
  progressData: {
    data:{calories: { date: string; value: number }[];
    weight: { date: string; value: number }[];
    workout: { date: string; value: number }[];}
  },
  isLoading?: boolean;
}

export function ProgressChart({ progressData, isLoading }: Props) {

  if (isLoading) return <>loading ...</>

  const { calories, weight, workout } = progressData.data;

  const weightChart = renameValueKey(weight, 'weight');
  const caloriesChart = renameValueKey(calories, 'calories');
  const workoutChart = renameValueKey(workout, 'minutes');

  console.log('Progress Data:', progressData.data);
  

  return (
    <div className="flex gap-6 items-stretch">
      {/* Weight Chart */}
      <div className="flex-1">
        <Card className="h-full">
          <CardHeader>
            <CardTitle>Weight Trend</CardTitle>
            <CardDescription>
              Showing your weight change over time
            </CardDescription>
          </CardHeader>
          <CardContent>
            <ChartContainer config={chartConfig}>
              <AreaChart
                data={weightChart}
                margin={{ left: 12, right: 12 }}
                width={600}
                height={200}
              >
                <CartesianGrid vertical={false} />
                <XAxis
                  dataKey="date"
                  tickFormatter={(value) => value.slice(0, 2)}
                  tickLine={false}
                  axisLine={false}
                  tickMargin={8}
                />
                <ChartTooltip
                  cursor={false}
                  content={<ChartTooltipContent indicator="line" />}
                />
                <Area
                  dataKey="weight"
                  type="monotone"
                  fill="var(--color-weight)"
                  fillOpacity={0.4}
                  stroke="var(--color-weight)"
                />
              </AreaChart>
            </ChartContainer>
          </CardContent>
        </Card>
      </div>

      {/* Calories Chart */}
      <div className="flex-1">
        <Card className="h-full">
          <CardHeader>
            <CardTitle>Calories Burned</CardTitle>
            <CardDescription>Tracking calories burned monthly</CardDescription>
          </CardHeader>
          <CardContent>
            <ChartContainer config={chartConfig}>
              <LineChart
                data={caloriesChart}
                margin={{ left: 12, right: 12 }}
                width={600}
                height={200}
              >
                <CartesianGrid vertical={false} />
                <XAxis
                  dataKey="date"
                  tickFormatter={(value) => value.slice(0, 2)}
                  tickLine={false}
                  axisLine={false}
                  tickMargin={8}
                />
                <ChartTooltip
                  cursor={false}
                  content={<ChartTooltipContent indicator="dot" />}
                />
                <Line
                  dataKey="calories"
                  type="monotone"
                  stroke="var(--color-calories)"
                  dot={{ r: 4 }}
                  strokeWidth={2}
                />
              </LineChart>
            </ChartContainer>
          </CardContent>
        </Card>
      </div>

      {/* Workout Chart */}
      <div className="flex-1">
        <Card className="h-full">
          <CardHeader>
            <CardTitle>Workout Summary</CardTitle>
            <CardDescription>Time spent working out each month</CardDescription>
          </CardHeader>
          <CardContent>
            <ChartContainer config={chartConfig}>
              <BarChart
                data={workoutChart}
                margin={{ left: 12, right: 12 }}
                width={600}
                height={200}
              >
                <CartesianGrid vertical={false} />
                <XAxis
                  dataKey="date"
                  tickFormatter={(value) => value.slice(0, 2)}
                  tickLine={false}
                  axisLine={false}
                  tickMargin={8}
                />
                <ChartTooltip
                  cursor={false}
                  content={<ChartTooltipContent indicator="line" />}
                />
                <Bar
                  dataKey="minutes"
                  fill="var(--color-minutes)"
                  radius={[4, 4, 0, 0]}
                />
              </BarChart>
            </ChartContainer>
          </CardContent>
        </Card>
      </div>
    </div>
  );
}
