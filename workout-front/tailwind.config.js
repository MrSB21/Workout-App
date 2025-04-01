// tailwind.config.js
module.exports = {
    content: [
      './src/**/*.{html,js,ts,jsx,tsx}',
    ],
    darkMode: 'media', // System preference-based dark mode
    theme: {
      extend: {
        colors: {
          // Primary colors
          primary: '#FF4D4D',
          secondary: '#4D79FF',
          
          // Accent colors
          'accent-teal': '#00CC99',
          'accent-gold': '#FFD700',
          
          // Feedback colors
          success: '#00CC99',
          warning: '#FFA726',
          error: '#FF4D4D',
          
          // Neutral colors with CSS variables
          background: 'var(--background)',
          surface: 'var(--surface)',
          text: 'var(--text)',
        },
        backgroundColor: {
          DEFAULT: 'var(--background)',
          surface: 'var(--surface)',
        },
        textColor: {
          DEFAULT: 'var(--text)',
        },
        fontFamily: {
          sans: ['Inter', 'sans-serif'],
        },
      },
    },
    plugins: [],
  }