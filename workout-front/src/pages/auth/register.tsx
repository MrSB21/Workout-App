import { Button } from '../../components/ui/button'

function RegisterPage() {
    return <div>
        <span>hello RegisterPage</span>
        <Button onClick={() => {
            console.log('hello from the button');
            
        }} className='cursor-pointer'>Click me </Button>
    </div>
}

export {RegisterPage}