import { Input } from '@/components/ui/input';
import { Label } from '@/components/ui/label';
// import { Button } from '@/components/ui/button';

interface ProfileFormProps {
  name: string;
  username: string;
  email: string;
}

export function ProfileForm({ name, username, email }: ProfileFormProps) {
  return (
    <form className="bg-card p-1 rounded-lg shadow-md w-full space-y-6">
      <h2 className="text-xl font-semibold text-left">Profile Information</h2>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-y-5 gap-x-12">
        {/* Name */}
        <div className="flex flex-col space-y-2">
          <Label htmlFor="name">Name</Label>
          <Input id="name" name="name" value={name} readOnly />
        </div>

        {/* Last Name */}
        {/*<div className="flex flex-col space-y-2">
          <Label htmlFor="lastName">Last Name</Label>
          <Input id="lastName" name="lastName" placeholder="Enter last name" />
        </div>*/}

        {/* Age */}
        {/*<div className="flex flex-col space-y-2">
          <Label htmlFor="age">Age</Label>
          <Input id="age" name="age" type="number" min="1" placeholder="Enter age" />
        </div>*/}

        {/* Gender */}
        {/*<div className="flex flex-col space-y-2">
          <Label htmlFor="gender">Gender</Label>
          <Input id="gender" name="gender" placeholder="Enter gender" />
        </div>*/}

        {/* Username - read-only */}
        <div className="flex flex-col space-y-2">
          <Label htmlFor="username">Username</Label>
          <Input id="username" name="username" value={username} readOnly />
        </div>

        {/* Email - read-only */}
        <div className="flex flex-col space-y-2">
          <Label htmlFor="email">Email</Label>
          <Input id="email" name="email" value={email} readOnly />
        </div>
      </div>
      {/*<div className="text-left">
        <Button type="submit">Update Profile</Button>
      </div>*/}
    </form>
  );
}
