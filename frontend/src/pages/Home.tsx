import React from 'react';
import Navbar from '../components/Navbar';

function Home() {
  return (
    <>
      <main className="min-h-screen flex flex-col items-center justify-center p-6">
        <h1 className="text-3xl font-bold mb-2">FlashCard Builder</h1>
        <p className="text-gray-600">
          AI-assisted FlashCard Builder
        </p>
      </main>
    </>
  );
}

export default Home;
