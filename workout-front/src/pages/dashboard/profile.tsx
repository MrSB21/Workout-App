import { useEffect, useState } from 'react';
import { ProfileForm } from '@/components/profile/profile-form';
import axios from 'axios';
// import { PasswordForm } from '@/components/profile/password-form';

export default function ProfilePage() {

  const [profile, setProfile] = useState({ name: '', username: '', email: '' });

  useEffect(() => {
    const token = localStorage.getItem('access_token');
    axios
      .get('http://localhost:8001/users/details', {
        headers: { Authorization: `Bearer ${token}` },
      })
      .then((res) => setProfile(res.data))
      .catch((err) => console.error('Failed to fetch profile', err));
  }, []);

  return (
    <div className="w-full px-1 space-y-6">
      <h1 className="text-3xl p-1 font-bold text-left">Profile</h1>
      <ProfileForm {...profile}/>
      {/* <PasswordForm /> */}
    </div>
  );
}

export { ProfilePage };
  
