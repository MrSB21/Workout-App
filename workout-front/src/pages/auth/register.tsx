import { RegisterForm } from '@/components/register-form';
import axios from 'axios';

interface RegisterFormType {
  email: string;
  username: string;
  password: string;
}

export default function RegisterPage() {
  function registerUser(data: RegisterFormType) {
    console.log(data);
    // todo update the code to request to the auth service!
    // axios.post('/auth/register', data).then(() => {
    //   console.log('register is complete!');
    // })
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
