// Run with: node hello.js

const greetings = [
  "Hello, curious human!",
  "Another day, another interesting idea.",
  "The console is feeling creative today.",
  "Small files, endless possibilities."
];

const greeting = greetings[Math.floor(Math.random() * greetings.length)];
console.log(greeting);
