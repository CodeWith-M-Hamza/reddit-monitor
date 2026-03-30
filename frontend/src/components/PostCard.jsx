import { Clock } from "lucide-react";

export default function PostCard({ post }) {
  return (
    <div className={`p-4 rounded-2xl shadow-md mb-4 border transition hover:shadow-xl
      ${post.relevant ? "bg-green-50 border-green-300" : "bg-white border-gray-200"}`}>

      {/* Top Badge */}
      {post.relevant && (
        <div className="inline-block px-2 py-1 bg-green-500 text-white text-xs font-semibold rounded-full mb-2">
          Relevant
        </div>
      )}

      {/* Title */}
      <h2 className="text-lg font-bold text-gray-800">{post.title}</h2>

      {/* Subreddit + Posted Time */}
      <div className="flex items-center justify-between mt-1 text-xs text-gray-500">
        <span>r/{post.subreddit}</span>
        <span className="flex items-center gap-1">
          <Clock size={12} /> {new Date(post.posted_at).toLocaleString()}
        </span>
      </div>

      {/* Content Preview */}
      <p className="mt-2 text-gray-700 text-sm">
        {post.preview || post.content?.slice(0, 100)}...
      </p>

      {/* View Link */}
      <a
        href={post.url}
        target="_blank"
        rel="noopener noreferrer"
        className="text-indigo-600 font-medium mt-2 inline-block hover:underline"
      >
        View Post →
      </a>
    </div>
  );
}