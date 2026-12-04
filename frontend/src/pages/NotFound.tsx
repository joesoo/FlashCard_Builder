import React from 'react';
import { Link } from 'react-router-dom';

function NotFound() {
  return (
    <main className="min-h-screen flex flex-col items-center justify-center p-6">
      <h1 className="text-3xl font-bold mb-2">404 - Page Not Found</h1>
      <p className="text-gray-600 mb-4">
        The page you are looking for does not exist.
      </p>
      <Link
        to="/"
        className="text-blue-600 hover:underline font-medium"
      >
        Go back home
      </Link>
    </main>
  );
}

export default NotFound;
