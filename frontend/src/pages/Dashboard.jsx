
// import { useEffect, useState } from "react";
// import Navbar from "../components/Navbar";
// import PostCard from "../components/PostCard";
// import {
//   getAllPosts,
//   getRelevantPosts,
//   runPipeline,
//   sendNotification
// } from "../services/api";

// export default function Dashboard() {
//   const [posts, setPosts] = useState([]);
//   const [relevantPosts, setRelevantPosts] = useState([]);
//   const [activeTab, setActiveTab] = useState("relevant");
//   const [notification, setNotification] = useState(""); // for inline notification

//   const fetchData = async () => {
//     const all = await getAllPosts();
//     const relevant = await getRelevantPosts();
//     setPosts(all);
//     setRelevantPosts(relevant);
//   };

//   useEffect(() => {
//     fetchData();
//   }, []);

//   const handleRunPipeline = async () => {
//     try {
//       const res = await runPipeline();
//       setNotification(`Pipeline completed! New: ${res.new_posts}, Relevant: ${res.relevant_posts}`);
//       fetchData();
//       // clear notification after 5 seconds
//       setTimeout(() => setNotification(""), 5000);
//     } catch (error) {
//       setNotification("Error running pipeline");
//       setTimeout(() => setNotification(""), 5000);
//     }
//   };

//   const handleNotify = async () => {
//     try {
//       const res = await sendNotification();
//       setNotification(res.message || "Email sent successfully!");
//       setTimeout(() => setNotification(""), 5000);
//     } catch (error) {
//       setNotification("Error sending email");
//       setTimeout(() => setNotification(""), 5000);
//     }
//   };

//   return (
//     <div className="flex h-screen bg-gray-100">
//       {/* Sidebar */}
//       <div className="w-64 bg-gray-900 text-white flex flex-col shadow-lg">
//         <div className="p-6 border-b border-gray-700">
//           <h1 className="text-2xl font-bold mb-2">Reddit Monitor</h1>
//           <p className="text-gray-400 text-sm">Dashboard</p>
//         </div>

//         <div className="flex-1 p-6 space-y-4">
//           <div className="bg-gray-800 p-4 rounded shadow">
//             <p className="text-gray-300 text-sm">Total Posts</p>
//             <p className="text-xl font-bold">{posts.length}</p>
//           </div>

//           <div className="bg-gray-800 p-4 rounded shadow">
//             <p className="text-gray-300 text-sm">Relevant Posts</p>
//             <p className="text-xl font-bold">{relevantPosts.length}</p>
//           </div>

//           <div className="space-y-2 mt-4">
//             <button
//               onClick={handleRunPipeline}
//               className="w-full bg-purple-600 hover:bg-purple-700 px-4 py-2 rounded transition"
//             >
//               Run Pipeline
//             </button>
//             <button
//               onClick={handleNotify}
//               className="w-full bg-red-500 hover:bg-red-600 px-4 py-2 rounded transition"
//             >
//               Send Email
//             </button>
//           </div>
//         </div>
//       </div>

//       {/* Main Content */}
//       <div className="flex-1 overflow-y-auto">
//         <Navbar />

//         <div className="p-6">
//           {/* Inline Notification */}
//           {notification && (
//             <div className="mb-4 p-4 bg-yellow-200 text-yellow-800 rounded shadow">
//               {notification}
//             </div>
//           )}

//           {/* Tabs */}
//           <div className="flex gap-4 mb-6">
//             <button
//               onClick={() => setActiveTab("relevant")}
//               className={`px-4 py-2 rounded 
//                 ${activeTab === "relevant" ? "bg-green-500 text-white" : "bg-gray-200"}`}
//             >
//               Relevant Posts
//             </button>

//             <button
//               onClick={() => setActiveTab("all")}
//               className={`px-4 py-2 rounded 
//                 ${activeTab === "all" ? "bg-blue-500 text-white" : "bg-gray-200"}`}
//             >
//               All Posts
//             </button>
//           </div>

//           {/* Content */}
//           {activeTab === "relevant" &&
//             relevantPosts.map((post, i) => <PostCard key={i} post={post} />)}

//           {activeTab === "all" &&
//             posts.map((post, i) => <PostCard key={i} post={post} />)}
//         </div>
//       </div>
//     </div>
//   );
// }















import { useEffect, useState } from "react";
import Navbar from "../components/Navbar";
import PostCard from "../components/PostCard";
import {
  getAllPosts,
  getRelevantPosts,
  runPipeline,
  sendNotification,
} from "../services/api";

export default function Dashboard() {
  const [posts, setPosts] = useState([]);
  const [relevantPosts, setRelevantPosts] = useState([]);
  const [activeTab, setActiveTab] = useState("relevant");
  const [notification, setNotification] = useState("");
  const [notificationType, setNotificationType] = useState("success");
  const [pipelineLoading, setPipelineLoading] = useState(false);
  const [emailLoading, setEmailLoading] = useState(false);
  const [sidebarOpen, setSidebarOpen] = useState(false);

  const fetchData = async () => {
    const all = await getAllPosts();
    const relevant = await getRelevantPosts();
    setPosts(all);
    setRelevantPosts(relevant);
  };

  useEffect(() => {
    fetchData();
  }, []);

  const showNotification = (msg, type = "success") => {
    setNotification(msg);
    setNotificationType(type);
    setTimeout(() => setNotification(""), 5000);
  };

  const handleRunPipeline = async () => {
    setPipelineLoading(true);
    try {
      const res = await runPipeline();
      showNotification(`Pipeline complete — ${res.new_posts} new, ${res.relevant_posts} relevant`, "success");
      fetchData();
    } catch {
      showNotification("Error running pipeline", "error");
    } finally {
      setPipelineLoading(false);
    }
  };

  const handleNotify = async () => {
    setEmailLoading(true);
    try {
      const res = await sendNotification();
      showNotification(res.message || "Email sent successfully!", "success");
    } catch {
      showNotification("Error sending email", "error");
    } finally {
      setEmailLoading(false);
    }
  };

  const displayedPosts = activeTab === "relevant" ? relevantPosts : posts;

  return (
    <>
      <style>{`
        @import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Sans:wght@300;400;500&display=swap');

        * { box-sizing: border-box; margin: 0; padding: 0; }

        :root {
          --bg: #0a0a0f;
          --surface: #111118;
          --surface2: #17171f;
          --border: rgba(255,255,255,0.06);
          --accent: #e8ff47;
          --accent2: #ff4d6d;
          --accent3: #4dffd2;
          --text: #f0f0f5;
          --muted: #6b6b80;
          --sidebar-w: 260px;
        }

        .dashboard-root {
          font-family: 'DM Sans', sans-serif;
          background: var(--bg);
          color: var(--text);
          min-height: 100vh;
          display: flex;
          position: relative;
        }

        /* ── Sidebar ── */
        .sidebar {
          width: var(--sidebar-w);
          background: var(--surface);
          border-right: 1px solid var(--border);
          display: flex;
          flex-direction: column;
          position: fixed;
          top: 0; left: 0; bottom: 0;
          z-index: 100;
          transition: transform 0.3s cubic-bezier(.4,0,.2,1);
        }

        .sidebar-logo {
          padding: 28px 24px 20px;
          border-bottom: 1px solid var(--border);
        }

        .logo-badge {
          display: inline-flex;
          align-items: center;
          gap: 10px;
          margin-bottom: 6px;
        }

        .logo-icon {
          width: 36px; height: 36px;
          background: var(--accent);
          border-radius: 10px;
          display: flex; align-items: center; justify-content: center;
          font-size: 18px;
        }

        .logo-text {
          font-family: 'Syne', sans-serif;
          font-weight: 800;
          font-size: 18px;
          color: var(--text);
          letter-spacing: -0.5px;
        }

        .logo-sub {
          font-size: 12px;
          color: var(--muted);
          letter-spacing: 0.05em;
          text-transform: uppercase;
        }

        .sidebar-stats {
          padding: 20px 16px;
          display: flex;
          flex-direction: column;
          gap: 10px;
        }

        .stat-card {
          background: var(--surface2);
          border: 1px solid var(--border);
          border-radius: 12px;
          padding: 14px 16px;
          display: flex;
          align-items: center;
          justify-content: space-between;
          transition: border-color 0.2s;
        }

        .stat-card:hover { border-color: rgba(232,255,71,0.2); }

        .stat-label {
          font-size: 12px;
          color: var(--muted);
          text-transform: uppercase;
          letter-spacing: 0.06em;
          margin-bottom: 4px;
        }

        .stat-value {
          font-family: 'Syne', sans-serif;
          font-size: 26px;
          font-weight: 700;
          color: var(--text);
          line-height: 1;
        }

        .stat-dot {
          width: 8px; height: 8px;
          border-radius: 50%;
          background: var(--accent3);
          box-shadow: 0 0 8px var(--accent3);
          animation: pulse 2s infinite;
        }

        .stat-dot.red { background: var(--accent2); box-shadow: 0 0 8px var(--accent2); }

        @keyframes pulse {
          0%, 100% { opacity: 1; transform: scale(1); }
          50% { opacity: 0.5; transform: scale(0.8); }
        }

        .sidebar-actions {
          padding: 0 16px 24px;
          display: flex;
          flex-direction: column;
          gap: 10px;
          margin-top: auto;
        }

        .btn-pipeline {
          width: 100%;
          padding: 13px 16px;
          border-radius: 12px;
          border: none;
          cursor: pointer;
          font-family: 'Syne', sans-serif;
          font-size: 14px;
          font-weight: 700;
          letter-spacing: 0.03em;
          display: flex; align-items: center; justify-content: center; gap: 8px;
          transition: all 0.2s;
          position: relative;
          overflow: hidden;
        }

        .btn-pipeline::after {
          content: '';
          position: absolute;
          inset: 0;
          background: rgba(255,255,255,0.1);
          opacity: 0;
          transition: opacity 0.2s;
        }

        .btn-pipeline:hover::after { opacity: 1; }
        .btn-pipeline:active { transform: scale(0.98); }

        .btn-run {
          background: var(--accent);
          color: #0a0a0f;
        }

        .btn-email {
          background: transparent;
          color: var(--text);
          border: 1px solid var(--border);
        }

        .btn-email:hover { border-color: var(--accent2); color: var(--accent2); }

        .spinner {
          width: 14px; height: 14px;
          border: 2px solid rgba(0,0,0,0.3);
          border-top-color: #000;
          border-radius: 50%;
          animation: spin 0.7s linear infinite;
        }

        .spinner.light {
          border-color: rgba(255,255,255,0.3);
          border-top-color: #fff;
        }

        @keyframes spin { to { transform: rotate(360deg); } }

        /* ── Main ── */
        .main {
          margin-left: var(--sidebar-w);
          flex: 1;
          display: flex;
          flex-direction: column;
          min-height: 100vh;
        }

        .topbar {
          background: var(--surface);
          border-bottom: 1px solid var(--border);
          padding: 16px 28px;
          display: flex;
          align-items: center;
          justify-content: space-between;
          position: sticky; top: 0; z-index: 50;
          backdrop-filter: blur(12px);
        }

        .topbar-title {
          font-family: 'Syne', sans-serif;
          font-size: 20px;
          font-weight: 700;
          letter-spacing: -0.3px;
        }

        .topbar-right {
          display: flex; align-items: center; gap: 12px;
        }

        .live-badge {
          display: flex; align-items: center; gap: 6px;
          background: rgba(77,255,210,0.08);
          border: 1px solid rgba(77,255,210,0.2);
          border-radius: 20px;
          padding: 5px 12px;
          font-size: 12px;
          color: var(--accent3);
          font-weight: 500;
        }

        .live-dot {
          width: 6px; height: 6px;
          background: var(--accent3);
          border-radius: 50%;
          animation: pulse 1.5s infinite;
        }

        .hamburger {
          display: none;
          background: none;
          border: 1px solid var(--border);
          color: var(--text);
          border-radius: 8px;
          padding: 6px 10px;
          cursor: pointer;
          font-size: 16px;
        }

        /* ── Content ── */
        .content {
          padding: 28px;
          flex: 1;
        }

        /* ── Notification ── */
        .notif {
          margin-bottom: 20px;
          padding: 14px 18px;
          border-radius: 12px;
          font-size: 14px;
          font-weight: 500;
          display: flex; align-items: center; gap: 10px;
          animation: slideIn 0.3s ease;
        }

        @keyframes slideIn {
          from { opacity: 0; transform: translateY(-8px); }
          to { opacity: 1; transform: translateY(0); }
        }

        .notif.success {
          background: rgba(77,255,210,0.08);
          border: 1px solid rgba(77,255,210,0.25);
          color: var(--accent3);
        }

        .notif.error {
          background: rgba(255,77,109,0.08);
          border: 1px solid rgba(255,77,109,0.25);
          color: var(--accent2);
        }

        /* ── Tabs ── */
        .tabs {
          display: flex;
          gap: 4px;
          background: var(--surface);
          border: 1px solid var(--border);
          border-radius: 12px;
          padding: 4px;
          width: fit-content;
          margin-bottom: 24px;
        }

        .tab-btn {
          padding: 9px 20px;
          border-radius: 9px;
          border: none;
          cursor: pointer;
          font-family: 'DM Sans', sans-serif;
          font-size: 13px;
          font-weight: 500;
          transition: all 0.2s;
          background: transparent;
          color: var(--muted);
        }

        .tab-btn.active {
          background: var(--surface2);
          color: var(--text);
          box-shadow: 0 1px 3px rgba(0,0,0,0.3);
        }

        .tab-btn .tab-count {
          display: inline-flex; align-items: center; justify-content: center;
          background: rgba(255,255,255,0.08);
          border-radius: 20px;
          padding: 1px 7px;
          font-size: 11px;
          margin-left: 6px;
          color: var(--muted);
        }

        .tab-btn.active .tab-count {
          background: var(--accent);
          color: #0a0a0f;
        }

        /* ── Posts Grid ── */
        .posts-grid {
          display: grid;
          grid-template-columns: repeat(auto-fill, minmax(340px, 1fr));
          gap: 16px;
        }

        .empty-state {
          grid-column: 1/-1;
          text-align: center;
          padding: 80px 20px;
          color: var(--muted);
        }

        .empty-icon {
          font-size: 48px;
          margin-bottom: 16px;
          opacity: 0.4;
        }

        .empty-title {
          font-family: 'Syne', sans-serif;
          font-size: 18px;
          font-weight: 700;
          color: var(--text);
          margin-bottom: 8px;
          opacity: 0.5;
        }

        .empty-sub {
          font-size: 14px;
          opacity: 0.6;
        }

        /* ── Mobile overlay ── */
        .sidebar-overlay {
          display: none;
          position: fixed; inset: 0;
          background: rgba(0,0,0,0.6);
          z-index: 99;
          backdrop-filter: blur(2px);
        }

        /* ── Responsive ── */
        @media (max-width: 768px) {
          .sidebar {
            transform: translateX(-100%);
          }

          .sidebar.open {
            transform: translateX(0);
          }

          .sidebar-overlay.open {
            display: block;
          }

          .main {
            margin-left: 0;
          }

          .hamburger {
            display: flex; align-items: center; justify-content: center;
          }

          .content {
            padding: 16px;
          }

          .posts-grid {
            grid-template-columns: 1fr;
          }

          .topbar {
            padding: 12px 16px;
          }
        }

        @media (max-width: 480px) {
          .tabs {
            width: 100%;
          }
          .tab-btn {
            flex: 1;
            text-align: center;
          }
        }
      `}</style>

      <div className="dashboard-root">
        {/* Mobile overlay */}
        <div
          className={`sidebar-overlay ${sidebarOpen ? "open" : ""}`}
          onClick={() => setSidebarOpen(false)}
        />

        {/* Sidebar */}
        <aside className={`sidebar ${sidebarOpen ? "open" : ""}`}>
          <div className="sidebar-logo">
            <div className="logo-badge">
              <div className="logo-icon">🔍</div>
              <span className="logo-text">RedditMonitor</span>
            </div>
            <div className="logo-sub">Intelligence Dashboard</div>
          </div>

          <div className="sidebar-stats">
            <div className="stat-card">
              <div>
                <div className="stat-label">Total Posts</div>
                <div className="stat-value">{posts.length}</div>
              </div>
              <div className="stat-dot" />
            </div>
            <div className="stat-card">
              <div>
                <div className="stat-label">Relevant Posts</div>
                <div className="stat-value">{relevantPosts.length}</div>
              </div>
              <div className="stat-dot red" />
            </div>
          </div>

          <div className="sidebar-actions">
            <button
              className="btn-pipeline btn-run"
              onClick={handleRunPipeline}
              disabled={pipelineLoading}
            >
              {pipelineLoading ? (
                <><div className="spinner" /> Running...</>
              ) : (
                <> ▶ Run Pipeline</>
              )}
            </button>
            <button
              className="btn-pipeline btn-email"
              onClick={handleNotify}
              disabled={emailLoading}
            >
              {emailLoading ? (
                <><div className="spinner light" /> Sending...</>
              ) : (
                <>✉ Send Email</>
              )}
            </button>
          </div>
        </aside>

        {/* Main */}
        <div className="main">
          {/* Topbar */}
          <header className="topbar">
            <div style={{ display: "flex", alignItems: "center", gap: "12px" }}>
              <button className="hamburger" onClick={() => setSidebarOpen(!sidebarOpen)}>
                ☰
              </button>
              <span className="topbar-title">Dashboard Overview</span>
            </div>
            <div className="topbar-right">
              <div className="live-badge">
                <div className="live-dot" />
                Live
              </div>
            </div>
          </header>

          {/* Content */}
          <div className="content">
            {/* Notification */}
            {notification && (
              <div className={`notif ${notificationType}`}>
                {notificationType === "success" ? "✓" : "✕"} {notification}
              </div>
            )}

            {/* Tabs */}
            <div className="tabs">
              <button
                className={`tab-btn ${activeTab === "relevant" ? "active" : ""}`}
                onClick={() => setActiveTab("relevant")}
              >
                Relevant
                <span className="tab-count">{relevantPosts.length}</span>
              </button>
              <button
                className={`tab-btn ${activeTab === "all" ? "active" : ""}`}
                onClick={() => setActiveTab("all")}
              >
                All Posts
                <span className="tab-count">{posts.length}</span>
              </button>
            </div>

            {/* Posts */}
            <div className="posts-grid">
              {displayedPosts.length === 0 ? (
                <div className="empty-state">
                  <div className="empty-icon">📭</div>
                  <div className="empty-title">No posts yet</div>
                  <div className="empty-sub">Click "Run Pipeline" to fetch Reddit posts</div>
                </div>
              ) : (
                displayedPosts.map((post, i) => <PostCard key={i} post={post} />)
              )}
            </div>
          </div>
        </div>
      </div>
    </>
  );
}