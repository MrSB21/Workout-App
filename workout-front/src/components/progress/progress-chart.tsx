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

// 🔹 Dummy chart data (replace with fetched data later)
const weightData = [
  { date: 'Jan', weight: 65 },
  { date: 'Feb', weight: 68.5 },
  { date: 'Mar', weight: 63 },
  { date: 'Apr', weight: 55 },
  { date: 'May', weight: 53 },
  { date: 'Jun', weight: 50 },
  { date: 'Jul', weight: 48 },
  { date: 'Aug', weight: 47.2 },
  { date: 'Sep', weight: 47 },
  { date: 'Oct', weight: 46 },
  { date: 'Nov', weight: 45 },
  { date: 'Dec', weight: 40 },
];

const caloriesData = [
  { date: 'Jan', calories: 1200 },
  { date: 'Feb', calories: 1350 },
  { date: 'Mar', calories: 1100 },
  { date: 'Apr', calories: 1500 },
  { date: 'May', calories: 1425 },
  { date: 'Jun', calories: 1600 },
  { date: 'Jul', calories: 1750 },
  { date: 'Aug', calories: 1680 },
  { date: 'Sep', calories: 1700 },
  { date: 'Oct', calories: 1800 },
  { date: 'Nov', calories: 1850 },
  { date: 'Dec', calories: 1900 },
];

const workoutData = [
  { date: 'Jan', minutes: 100 },
  { date: 'Feb', minutes: 130 },
  { date: 'Mar', minutes: 90 },
  { date: 'Apr', minutes: 150 },
  { date: 'May', minutes: 140 },
  { date: 'Jun', minutes: 160 },
  { date: 'Jul', minutes: 200 },
  { date: 'Aug', minutes: 180 },
  { date: 'Sep', minutes: 170 },
  { date: 'Oct', minutes: 185 },
  { date: 'Nov', minutes: 190 },
  { date: 'Dec', minutes: 210 },
];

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

export function ProgressChart() {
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
                data={weightData}
                margin={{ left: 12, right: 12 }}
                width={600}
                height={200}
              >
                <CartesianGrid vertical={false} />
                <XAxis
                  dataKey="date"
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
                data={caloriesData}
                margin={{ left: 12, right: 12 }}
                width={600}
                height={200}
              >
                <CartesianGrid vertical={false} />
                <XAxis
                  dataKey="date"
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
                data={workoutData}
                margin={{ left: 12, right: 12 }}
                width={600}
                height={200}
              >
                <CartesianGrid vertical={false} />
                <XAxis
                  dataKey="date"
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
