import { NavLink } from 'react-router-dom';
import { FiHome, FiSettings } from 'react-icons/fi';

const navLinkClass = ({ isActive }: { isActive: boolean }) =>
  `inline-flex items-center justify-center px-3 py-2 rounded-lg font-medium transition ${
    isActive
      ? 'bg-blue-600 text-white'
      : 'text-gray-700 hover:bg-gray-100'
  }`;

function Navbar() {
  return (
    <nav className="w-full border-b border-gray-200 bg-white px-6 py-3">
      <div className="max-w-5xl mx-auto flex items-center justify-between">
        <NavLink
          to="/"
          end
          aria-label="Home"
          title="Home"
          className={navLinkClass}
        >
          <FiHome className="w-5 h-5" />
        </NavLink>

        <div className="flex items-center gap-2">
          <NavLink to="/chat" className={navLinkClass}>
            Chat
          </NavLink>
          <NavLink to="/build" className={navLinkClass}>
            Build
          </NavLink>
        </div>

        <NavLink
          to="/settings"
          aria-label="Settings"
          title="Settings"
          className={navLinkClass}
        >
          <FiSettings className="w-5 h-5" />
        </NavLink>
      </div>
    </nav>
  );
}

export default Navbar;
