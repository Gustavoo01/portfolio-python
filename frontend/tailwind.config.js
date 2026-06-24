/** @type {import('tailwindcss').Config} */
export default {
  content: ['./index.html', './src/**/*.{vue,js,ts}'],
  darkMode: 'class',
  theme: {
    extend: {
      fontFamily: {
        sans: ['Inter', 'system-ui', 'sans-serif'],
        serif: ['Fraunces', 'Georgia', 'serif'],
        mono: ['JetBrains Mono', 'monospace'],
      },
      colors: {
        ink: {
          50:  '#fafaf9',
          100: '#f4f4f2',
          200: '#e5e5e1',
          300: '#c8c8c2',
          400: '#a3a39c',
          500: '#7d7d74',
          600: '#5d5d55',
          700: '#3d3d37',
          800: '#222220',
          900: '#13131210',
          950: '#0a0a09',
        },
        accent: {
          DEFAULT: '#a07e3c',
          deep: '#6b5126',
        },
      },
      typography: {
        DEFAULT: {
          css: {
            maxWidth: 'none',
          },
        },
      },
    },
  },
  plugins: [],
}
