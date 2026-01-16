/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    "./site/**/*.{html,js}",
  ],
  theme: {
    extend: {
      colors: {
        'primary-green': '#10B981',
        'secondary-green': '#059669',
        'light-green': '#D1FAE5',
        'white': '#FFFFFF',
        'gray-100': '#F3F4F6',
        'gray-800': '#1F2937',
      },
    },
  },
  plugins: [],
}