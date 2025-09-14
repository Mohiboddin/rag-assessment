// JobStatus.tsx
import React, { useEffect, useState } from "react";

type Job = {
  id: number;
  name: string;
  progress: number;
  status: "running" | "completed";
};

const JobStatus: React.FC = () => {
  const [jobs, setJobs] = useState<Job[]>([]);

  useEffect(() => {
    // initialize 5 jobs
    const initialJobs: Job[] = Array.from({ length: 5 }, (_, i) => ({
      id: i,
      name: `Job ${i + 1}`,
      progress: 0,
      status: "running",
    }));
    setJobs(initialJobs);

    const interval = setInterval(() => {
      setJobs((prevJobs) =>
        prevJobs.map((job) => {
          if (job.status === "completed") return job;
          const newProgress = Math.min(job.progress + Math.floor(Math.random() * 20), 100);
          return {
            ...job,
            progress: newProgress,
            status: newProgress >= 100 ? "completed" : "running",
          };
        })
      );
    }, 1000);

    return () => clearInterval(interval);
  }, []);

  return (
    <div style={{ padding: "20px", fontFamily: "Arial" }}>
      <h2>Real-time Job Status</h2>
      {jobs.map((job) => (
        <div key={job.id} style={{ marginBottom: "12px" }}>
          <strong>{job.name}</strong> - {job.status.toUpperCase()}
          <div
            style={{
              background: "#ddd",
              borderRadius: "8px",
              height: "20px",
              width: "300px",
              marginTop: "4px",
              overflow: "hidden",
            }}
          >
            <div
              style={{
                height: "100%",
                width: `${job.progress}%`,
                background: job.status === "completed" ? "green" : "orange",
                transition: "width 0.5s",
              }}
            />
          </div>
          <span>{job.progress}%</span>
        </div>
      ))}
    </div>
  );
};

export default JobStatus;

