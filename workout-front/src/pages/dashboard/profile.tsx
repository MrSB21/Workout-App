import { ProfileForm } from '@/components/profile/profile-form';
import { PasswordForm } from '@/components/profile/password-form';

export default function ProfilePage() {
  return (
    <div className="w-full px-1 space-y-6">
      <h1 className="text-3xl p-1 font-bold text-left">Profile</h1>
      <ProfileForm />
      <PasswordForm />
    </div>
  );
}

  
  
