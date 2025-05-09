import { RegisterForm } from '@/components/register-form';
import { axiosClient } from '@/axiosClient';
import { useNavigate } from 'react-router-dom';
interface RegisterFormType {
  email: string;
  username: string;
  password: string;
}

export default function RegisterPage() {
  const navigate = useNavigate();
  const client = axiosClient('AUTH');

  function registerUser(data: RegisterFormType) {
    console.log(data);
    client.post('auth/register', data).then((res) => {
      console.log(res);
      if (res.data && res.data.access_token && res.data.refresh_token) {
        localStorage.setItem('access_token', res.data.access_token);
        localStorage.setItem('refresh_token', res.data.refresh_token);
        navigate('/dashboard');
      }
    });
  }
  return (
    <div className="grid min-h-svh lg:grid-cols-2">
      <div className="flex flex-col gap-4 p-6 md:p-10">
        <div className="flex flex-1 items-center justify-center">
          <div className="w-full max-w-xs">
            <RegisterForm
              onSubmit={(formData) =>
                registerUser(formData as unknown as RegisterFormType)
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

export { RegisterPage };
