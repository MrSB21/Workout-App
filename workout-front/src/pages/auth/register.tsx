import { ModeToggle } from '@/components/mode-toggle';
import { Button } from '../../components/ui/button';

function RegisterPage() {
  return (
    <div>
      <span>hello RegisterPage</span>
      <ModeToggle />
      <Button
        onClick={() => {
          console.log('hello from the button');
        }}
        className="cursor-pointer"
      >
        Click me{' '}
      </Button>
    </div>
  );
}

export { RegisterPage };
