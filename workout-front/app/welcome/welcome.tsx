import logoDark from "./logo-dark.svg";
import logoLight from "./logo-light.svg";

export function Welcome() {
  return (
    <div className="bg-backgroun">hello worldddd

        {
          !!window && (
            `System Dark Mode: ${window.matchMedia('(prefers-color-scheme: dark)').matches ? 'Enabled' : 'Disabled'}`
          )
        }
    
    </div>
  );
}

