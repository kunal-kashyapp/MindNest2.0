const express = require('express');
const User = require('../models/User');
const Appointment = require('../models/Appointment');
const ForumThread = require('../models/ForumThread');
const ForumComment = require('../models/ForumComment');
const Resource = require('../models/Resource');
const router = express.Router();

// Overview stats for dashboard
router.get('/stats', async (req, res) => {
  const totalUsers = await User.countDocuments();
  const students = await User.countDocuments({ role: 'student' });
  const counselors = await User.countDocuments({ role: 'counselor' });
  const volunteers = await User.countDocuments({ role: 'volunteer' });
  const appointments = await Appointment.countDocuments();
  const pendingAppointments = await Appointment.countDocuments({ status: 'pending' });
  const resources = await Resource.countDocuments();
  const threads = await ForumThread.countDocuments();
  const comments = await ForumComment.countDocuments();
  res.json({ totalUsers, students, counselors, volunteers, appointments, pendingAppointments, resources, threads, comments });
});

// Analytics: Appointments per day for last 7 days
router.get('/analytics/appointments-week', async (req, res) => {
  const week = [...Array(7)].map((_, i) => {
    let date = new Date();
    date.setDate(date.getDate() - i);
    date.setHours(0,0,0,0);
    return date;
  }).reverse();

  const data = await Promise.all(week.map(async (d) =>
    Appointment.countDocuments({ date: { $gte: d, $lt: new Date(d.getTime() + 24*60*60*1000) } })
  ));
  res.json({ days: week.map(d => d.toISOString().slice(0,10)), counts: data });
});

// List all appointments
router.get('/appointments', async (req, res) => {
  const appointments = await Appointment.find().populate('studentId counselorId');
  res.json(appointments);
});

// Update appointment status
router.post('/appointments/:id', async (req, res) => {
  const { status } = req.body;
  await Appointment.findByIdAndUpdate(req.params.id, { status });
  res.sendStatus(200);
});

// List all users
router.get('/users', async (req, res) => {
  const users = await User.find();
  res.json(users);
});

// Update user role
router.post('/users/:id/role', async (req, res) => {
  const { role } = req.body;
  await User.findByIdAndUpdate(req.params.id, { role });
  res.sendStatus(200);
});

// List reported forum threads
router.get('/forum/reported', async (req, res) => {
  const threads = await ForumThread.find({ reported: true });
  res.json(threads);
});

// Delete forum thread
router.delete('/forum/thread/:id', async (req, res) => {
  await ForumThread.findByIdAndDelete(req.params.id);
  res.sendStatus(200);
});

module.exports = router;
