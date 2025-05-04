import { ReactElement } from 'react';
import { Button } from '@/components/ui/button';
import { Card, CardContent } from '@/components/ui/card';
import {
  LayoutGridIcon,
  DumbbellIcon,
  LogInIcon,
  UserPlusIcon,
  MoonIcon,
  SunIcon,
} from 'lucide-react';
import { useQueryClient } from '@tanstack/react-query';
import { useNavigate } from 'react-router-dom';
import { useTheme } from './components/theme-provider';
import './App.css';

const addresses = {
  LOGIN_PATH: 'auth/login',
  REGISTER_PATH: 'auth/register',
} as const;

function App(): ReactElement {
  const navigate = useNavigate();
  const queryClient = useQueryClient();
  const userDetails = queryClient.getQueryData(['userDetails']) as
    | { name?: string }
    | undefined;
  const { theme, setTheme } = useTheme();

  return (
    <div className="min-h-screen flex flex-col overflow-x-hidden">
      {/* Header */}
      <header className="flex flex-wrap justify-between items-center px-4 sm:px-6 py-4 shadow-md bg-white dark:bg-zinc-900">
        <div className="flex items-center gap-2 text-2xl font-bold">
          <DumbbellIcon className="w-6 h-6" />
          FitPlanner
        </div>
        <div className="flex items-center gap-2 sm:gap-4 mt-2 sm:mt-0">
          <Button
            variant="ghost"
            size="icon"
            className="cursor-pointer"
            onClick={() => setTheme(theme === 'dark' ? 'light' : 'dark')}
            aria-label="Toggle theme"
          >
            {theme === 'dark' ? (
              <SunIcon className="w-5 h-5" />
            ) : (
              <MoonIcon className="w-5 h-5" />
            )}
          </Button>
          {userDetails ? (
            <Button
              onClick={() => navigate('/dashboard')}
              className="cursor-pointer"
            >
              👋 {userDetails.name}
            </Button>
          ) : (
            <>
              <Button
                variant="outline"
                className="flex items-center gap-2 cursor-pointer"
                onClick={() => navigate(addresses.LOGIN_PATH)}
              >
                <LogInIcon className="w-4 h-4" /> Login
              </Button>
              <Button
                className="flex items-center gap-2 cursor-pointer"
                onClick={() => navigate(addresses.REGISTER_PATH)}
              >
                <UserPlusIcon className="w-4 h-4" /> Register
              </Button>
            </>
          )}
        </div>
      </header>

      {/* Hero Section */}
      <section className="flex flex-col-reverse lg:flex-row items-center justify-between px-4 sm:px-6 lg:px-20 py-16 bg-gradient-to-br from-purple-100 to-white dark:from-zinc-900 dark:to-zinc-800">
        <div className="lg:w-1/2 space-y-6">
          <h1 className="text-4xl md:text-5xl font-bold leading-tight">
            Your Personal Workout Planner
          </h1>
          <p className="text-lg text-muted-foreground">
            Get personalized workout plans tailored to your goals. Whether it's
            fat loss, muscle gain, or body recomposition, we’ve got you covered.
          </p>
          <div className="flex gap-4 flex-wrap">
            <Button
              size="lg"
              className="cursor-pointer"
              onClick={() => navigate(addresses['REGISTER_PATH'])}
            >
              Get Started
            </Button>
            <Button variant="outline" size="lg">
              Learn More
            </Button>
          </div>
        </div>
        <div className="lg:w-1/2 mb-10 lg:mb-0">
          <img
            src="https://images.unsplash.com/photo-1558611848-73f7eb4001a1?auto=format&fit=crop&w=1000&q=80"
            alt="Workout Illustration"
            className="rounded-xl shadow-lg w-full h-auto max-w-full"
          />
          <p className="text-xs text-muted-foreground mt-2 text-center">
            Photo by{' '}
            <a
              href="https://unsplash.com/@loganmiller"
              target="_blank"
              rel="noopener noreferrer"
              className="underline"
            >
              Logan Weaver
            </a>{' '}
            on{' '}
            <a
              href="https://unsplash.com"
              target="_blank"
              rel="noopener noreferrer"
              className="underline"
            >
              Unsplash
            </a>
          </p>
        </div>
      </section>

      {/* Features */}
      <section className="px-4 sm:px-6 lg:px-20 py-16 bg-white dark:bg-zinc-900">
        <h2 className="text-3xl font-bold text-center mb-10">
          Why FitPlanner?
        </h2>
        <div className="grid gap-8 grid-cols-1 sm:grid-cols-2 md:grid-cols-3">
          <Card className="text-center p-6">
            <CardContent>
              <LayoutGridIcon className="mx-auto h-8 w-8 mb-4" />
              <h3 className="text-xl font-semibold">Custom Plans</h3>
              <p className="text-muted-foreground">
                Personalized workouts created using your fitness level, goals,
                and preferences.
              </p>
            </CardContent>
          </Card>
          <Card className="text-center p-6">
            <CardContent>
              <DumbbellIcon className="mx-auto h-8 w-8 mb-4" />
              <h3 className="text-xl font-semibold">Goal Focused</h3>
              <p className="text-muted-foreground">
                Choose from fat loss, muscle building, or body recomposition
                paths.
              </p>
            </CardContent>
          </Card>
          <Card className="text-center p-6">
            <CardContent>
              <UserPlusIcon className="mx-auto h-8 w-8 mb-4" />
              <h3 className="text-xl font-semibold">Easy Onboarding</h3>
              <p className="text-muted-foreground">
                Sign up and get your first week of workouts in just 2 minutes.
              </p>
            </CardContent>
          </Card>
        </div>
      </section>

      {/* Footer */}
      <footer className="text-center py-6 text-sm text-muted-foreground bg-gray-50 dark:bg-zinc-950">
        © {new Date().getFullYear()} FitPlanner. All rights reserved.
      </footer>
    </div>
  );
}

export default App;
