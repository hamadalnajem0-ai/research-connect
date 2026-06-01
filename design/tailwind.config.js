/** @type {import('tailwindcss').Config} */
module.exports = {
  theme: {
    extend: {
      colors: {
        brand: {
          primary: '#2563EB',   // Royal Blue
          secondary: '#10B981', // Emerald Green
          accent: '#F59E0B',    // Amber
        },
        surface: {
          main: '#F9FAFB',
          card: '#FFFFFF',
        },
        content: {
          primary: '#111827',
          secondary: '#4B5563',
          muted: '#6B7280',
        }
      },
      fontFamily: {
        sans: ['Inter', 'system-ui', 'sans-serif'],
      },
      borderRadius: {
        'md': '6px',
        'lg': '8px',
      }
    },
  },
  plugins: [],
}
