import React, { useEffect, useState } from "react";
import axios from "axios";
import { BarChart, Bar, XAxis, YAxis, Tooltip, ResponsiveContainer, CartesianGrid, PieChart, Pie, Cell, Legend } from "recharts";

export default function Admin() {
  const [stats, setStats] = useState({});
  const [appointments, setAppointments] = useState([]);
  const [users, setUsers] = useState([]);
  const [reported, setReported] = useState([]);
  const [apptChart, setApptChart] = useState({ days: [], counts: [] });

  useEffect(() => {
    axios.get("/admin/stats").then(res => setStats(res.data));
    axios.get("/admin/appointments").then(res => setAppointments(res.data));
    axios.get("/admin/users").then(res => setUsers(res.data));
    axios.get("/admin/forum/reported").then(res => setReported(res.data));
    axios.get("/admin/analytics/appointments-week").then(res => setApptChart(res.data));
  }, []);

  // Inline update helpers
  const handleStatus = (id, status) => {
    axios.post(`/admin/appointments/${id}`, { status }).then(() => window.location.reload());
  };

  const handleRole = (id, role) => {
    axios.post(`/admin/users/${id}/role`, { role }).then(() => window.location.reload());
  };

  const handleDeleteThread = (id) => {
    axios.delete(`/admin/forum/thread/${id}`).then(() => window.location.reload());
  };

  const COLORS = ["#8884d8", "#82ca9d", "#ffc658", "#d0ed57"];

  return (
    <div style={{maxWidth: "1000px", margin: "auto", fontFamily: "sans-serif"}}>
      <h1>MindNest Admin Dashboard</h1>
      <section style={{background: "#f7f7f7", padding: "20px", borderRadius: "10px", marginBottom: 20}}>
        <h2>Overview</h2>
        <ul>
          <li><b>Total Users:</b> {stats.totalUsers}</li>
          <li>Students: {stats.students}</li>
          <li>Counselors: {stats.counselors}</li>
          <li>Volunteers: {stats.volunteers}</li>
          <li>Appointments: {stats.appointments}</li>
          <li>Pending Appointments: {stats.pendingAppointments}</li>
          <li>Resources: {stats.resources}</li>
          <li>Forum Threads: {stats.threads}</li>
          <li>Forum Comments: {stats.comments}</li>
        </ul>
      </section>

      <section style={{background: "#e8f4fd", padding: "20px", borderRadius: "10px", marginBottom: 20}}>
        <h2>7-Day Appointments Analytics</h2>
        <ResponsiveContainer width="100%" height={220}>
          <BarChart data={apptChart.days?.map((d, i) => ({ day: d, count: apptChart.counts?.[i] }))}>
            <XAxis dataKey="day" />
            <YAxis allowDecimals={false} />
            <Tooltip />
            <CartesianGrid strokeDasharray="3 3" />
            <Bar dataKey="count" fill="#8884d8" />
          </BarChart>
        </ResponsiveContainer>
      </section>

      <section>
        <h2>Appointments</h2>
        <table style={{width:"100%", borderCollapse:"collapse"}}>
          <thead>
            <tr style={{background:"#ffeeee"}}>
              <th>Student</th>
              <th>Counselor</th>
              <th>Date</th>
              <th>Status</th>
              <th>Change Status</th>
            </tr>
          </thead>
          <tbody>
            {appointments.map(appt => (
              <tr key={appt._id}>
                <td>{appt.studentId?.name}</td>
                <td>{appt.counselorId?.name}</td>
                <td>{new Date(appt.date).toLocaleString()}</td>
                <td>{appt.status}</td>
                <td>
                  <button onClick={() => handleStatus(appt._id, "approved")}>Approve</button>
                  <button onClick={() => handleStatus(appt._id, "denied")}>Deny</button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </section>

      <section>
        <h2>User Management</h2>
        <table style={{width:"100%", borderCollapse:"collapse"}}>
          <thead>
            <tr style={{background:"#eeffee"}}>
              <th>Name</th>
              <th>Email</th>
              <th>Role</th>
              <th>Actions</th>
            </tr>
          </thead>
          <tbody>
            {users.map(user => (
              <tr key={user._id}>
                <td>{user.name}</td>
                <td>{user.email}</td>
                <td>{user.role}</td>
                <td>
                  <select defaultValue={user.role} onChange={e => handleRole(user._id, e.target.value)}>
                    <option value="student">Student</option>
                    <option value="counselor">Counselor</option>
                    <option value="volunteer">Volunteer</option>
                    <option value="admin">Admin</option>
                  </select>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </section>

      <section>
        <h2>Reported Forum Posts</h2>
        <ul>
          {reported.map(thread => (
            <li key={thread._id}>
              {thread.title} 
              <button style={{marginLeft:10}} onClick={() => handleDeleteThread(thread._id)}>Delete</button>
            </li>
          ))}
        </ul>
      </section>
    </div>
  );
}
