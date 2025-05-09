import { GalleryVerticalEnd } from 'lucide-react';
import { LoginForm } from '@/components/login-form';
import axios from 'axios';
import { axiosClient } from '@/axiosClient';
import { useNavigate } from 'react-router-dom';

interface LoginUserForm {
  username: string;
  password: string;
}

const client = axiosClient('AUTH');

function LoginPage() {
  const navigate = useNavigate();

  const handleLogin = (data: LoginUserForm) => {
    console.log(data);
    client.post('/auth/login', data).then((res) => {
      console.log(res);
      if (res.data && res.data.access_token && res.data.refresh_token) {
        localStorage.setItem('access_token', res.data.access_token);
        localStorage.setItem('refresh_token', res.data.refresh_token);
        navigate('/dashboard');
      }
    });
  };

  return (
    <div className="grid min-h-svh lg:grid-cols-2">
      <div className="flex flex-col gap-4 p-6 md:p-10">
        <div className="flex flex-1 items-center justify-center">
          <div className="w-full max-w-xs">
            <LoginForm
              onSubmit={(formData) =>
                handleLogin(formData as unknown as LoginUserForm)
              }
            />
          </div>
        </div>
      </div>
      <div className="relative hidden bg-muted lg:block">
        <img
          src="/placeholder.svg"
          alt="Image"
          className="absolute inset-0 h-full w-full object-cover dark:brightness-[0.2] dark:grayscale"
        />
      </div>
    </div>
  );
}

export { LoginPage };
