import { useState } from "react";

const API_URL = "http://localhost:7860";

export default function App() {
  const [file, setFile] = useState<File | null>(null);
  const [status, setStatus] = useState<any>(null);
  const [taskId, setTaskId] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);

  const handleUpload = async () => {
    if (!file) return;
    setLoading(true);
    setStatus(null);
    setTaskId(null);

    try {
      const formData = new FormData();
      formData.append("file", file);

      // ۱. ارسال عکس به بک‌اند
      const res = await fetch(`${API_URL}/api/upload`, {
        method: "POST",
        body: formData,
      });
      const data = await res.json();
      setTaskId(data.task_id);

      // ۲. بررسی مداوم وضعیت پردازش هر ۲ ثانیه
      const poll = setInterval(async () => {
        const statusRes = await fetch(`${API_URL}/api/status/${data.task_id}`);
        const statusData = await statusRes.json();
        setStatus(statusData);

        if (statusData.status === "success" || statusData.status === "failed") {
          clearInterval(poll);
          setLoading(false);
        }
      }, 2000);
    } catch (error) {
      console.error(error);
      setStatus({ status: "failed", error: "خطا در ارتباط با سرور" });
      setLoading(false);
    }
  };

  return (
    <div style={{ maxWidth: "800px", margin: "40px auto", fontFamily: "Tahoma, sans-serif", textAlign: "center", direction: "rtl", padding: "20px" }}>
      <h1 style={{ color: "#333", marginBottom: "10px" }}>سامانه استانداردسازی تصاویر محصول</h1>
      <p style={{ color: "#666", marginBottom: "30px" }}>تصویر محصول خود را آپلود کنید تا پس‌زمینه آن حذف و نور و رنگ آن اصلاح شود.</p>
      
      <div style={{ margin: "20px 0", padding: "30px", border: "2px dashed #007bff", borderRadius: "12px", backgroundColor: "#f8f9fa" }}>
        <input 
          type="file" 
          accept="image/*" 
          onChange={(e) => setFile(e.target.files ? e.target.files[0] : null)} 
          style={{ marginBottom: "20px", fontSize: "16px" }}
        />
        <br />
        <button 
          onClick={handleUpload} 
          disabled={!file || loading}
          style={{ 
            padding: "12px 40px", 
            cursor: file && !loading ? "pointer" : "not-allowed", 
            backgroundColor: file && !loading ? "#007bff" : "#ccc", 
            color: "white", 
            border: "none", 
            borderRadius: "8px", 
            fontSize: "16px",
            fontWeight: "bold",
            transition: "0.3s"
          }}
        >
          {loading ? "در حال پردازش..." : "آپلود و پردازش"}
        </button>
      </div>

      {status && (
        <div style={{ marginTop: "20px", padding: "20px", background: "#e9ecef", borderRadius: "12px" }}>
          <p style={{ fontSize: "18px", fontWeight: "bold" }}>
            وضعیت: <span style={{ color: status.status === "success" ? "green" : status.status === "failed" ? "red" : "orange" }}>
              {status.status === "pending" ? "در صف پردازش..." : status.status === "success" ? "پردازش با موفقیت انجام شد ✅" : status.status === "failed" ? "خطا در پردازش ❌" : status.status}
            </span>
          </p>
          
          {status.status === "success" && taskId && (
            <div style={{ marginTop: "20px", display: "flex", flexDirection: "column", alignItems: "center" }}>
              <a 
                href={`${API_URL}/api/result/${taskId}`} 
                download 
                style={{ padding: "12px 30px", background: "#28a745", color: "white", textDecoration: "none", borderRadius: "8px", fontSize: "16px", fontWeight: "bold", marginBottom: "30px" }}
              >
                ⬇️ دانلود تصویر استانداردشده
              </a>
              
              <div style={{ display: "flex", gap: "30px", justifyContent: "center", flexWrap: "wrap" }}>
                <div style={{ textAlign: "center" }}>
                  <h4 style={{ marginBottom: "10px" }}>عکس اصلی</h4>
                  <img src={`${API_URL}/api/original/${taskId}`} alt="Original" style={{ width: "300px", borderRadius: "8px", border: "1px solid #ccc", boxShadow: "0 4px 8px rgba(0,0,0,0.1)" }} />
                </div>
                <div style={{ textAlign: "center" }}>
                  <h4 style={{ marginBottom: "10px" }}>عکس استانداردشده</h4>
                  <img src={`${API_URL}/api/result/${taskId}`} alt="Result" style={{ width: "300px", borderRadius: "8px", border: "2px solid #28a745", boxShadow: "0 4px 8px rgba(0,0,0,0.2)" }} />
                </div>
              </div>
            </div>
          )}
        </div>
      )}
    </div>
  );
}