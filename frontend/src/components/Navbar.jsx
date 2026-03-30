import { Bell, RefreshCw } from "lucide-react";

export default function Navbar({ onRunPipeline, onNotify }) {
  return (
    <div className="bg-white shadow-md sticky top-0 z-50">

      {/* Top Navbar */}
      <div className="flex items-center justify-between px-6 py-4 border-b">

        {/* Left: Logo + Title */}
        <div className="flex items-center gap-3">
          <div className="bg-indigo-600 text-white p-2 rounded-lg">
            📊
          </div>
          <h1 className="text-xl font-bold text-gray-800">
            Reddit Monitor
          </h1>
        </div>

        {/* Right: Actions */}
        <div className="flex items-center gap-3">

          <button
            onClick={onRunPipeline}
            className="flex items-center gap-2 bg-indigo-600 hover:bg-indigo-700 text-white px-4 py-2 rounded-lg transition"
          >
            <RefreshCw size={16} />
            Run
          </button>

          <button
            onClick={onNotify}
            className="flex items-center gap-2 bg-red-500 hover:bg-red-600 text-white px-4 py-2 rounded-lg transition"
          >
            <Bell size={16} />
            Notify
          </button>

          {/* Status Indicator */}
          <div className="flex items-center gap-2 text-sm text-gray-500">
            <span className="w-2 h-2 bg-green-500 rounded-full"></span>
            Live
          </div>

        </div>
      </div>

      {/* Header Section */}
      <div className="px-6 py-4 bg-gray-50">
        <h2 className="text-2xl font-semibold text-gray-800">
          Dashboard Overview
        </h2>
        <p className="text-gray-500 text-sm mt-1">
          Monitor Reddit posts, filter relevant content, and trigger notifications.
        </p>
      </div>

    </div>
  );
}