'use client';

import { useState, useEffect, useCallback } from 'react'
import { useAuth } from '@/hooks/useAuth'
import { taskService } from '@/services/taskService'
import { Task } from '@/lib/types'
import TaskList from '@/components/tasks/TaskList'
import TaskFilter from '@/components/tasks/TaskFilter'
import ProtectedRoute from '@/components/layout/ProtectedRoute'
import AppHeader from '@/components/layout/AppHeader'

export default function TasksPage() {
  const { user } = useAuth();
  const [tasks, setTasks] = useState<Task[]>([]);
  const [filteredTasks, setFilteredTasks] = useState<Task[]>([]);
  const [filter, setFilter] = useState<'all' | 'active' | 'completed'>('all');
  const [loading, setLoading] = useState(true);
  const [showForm, setShowForm] = useState(false);
  
  // Form state
  const [title, setTitle] = useState('');
  const [description, setDescription] = useState('');
  const [formError, setFormError] = useState('');
  const [isSubmitting, setIsSubmitting] = useState(false);

  const loadTasks = useCallback(async () => {
    try {
      setLoading(true);
      console.log('Loading tasks...');
      const userTasks = await taskService.getAllTasks();
      console.log('Tasks loaded:', userTasks);
      setTasks(userTasks);
    } catch (error) {
      console.error('Error loading tasks:', error);
    } finally {
      setLoading(false);
    }
  }, []);

  // Load tasks when user changes
  useEffect(() => {
    if (user) {
      loadTasks();
    } else {
      setLoading(false);
    }
  }, [user, loadTasks]);

  // Apply filter when tasks or filter changes
  useEffect(() => {
    let result = [...tasks];

    if (filter === 'active') {
      result = result.filter(task => !task.completed);
    } else if (filter === 'completed') {
      result = result.filter(task => task.completed);
    }

    setFilteredTasks(result);
  }, [tasks, filter]);

  const handleAddTask = async () => {
    console.log('Form submitted!');
    
    // Validate
    if (!title.trim()) {
      setFormError('Title is required');
      return;
    }

    setIsSubmitting(true);
    setFormError('');

    try {
      console.log('Creating task with title:', title);
      const newTask = await taskService.createTask({
        title: title.trim(),
        description: description || undefined,
        completed: false,
        priority: 'medium',
        dueDate: undefined
      });
      console.log('Task created:', newTask);
      
      setTasks(prevTasks => [...prevTasks, newTask]);
      setTitle('');
      setDescription('');
      setShowForm(false);
    } catch (error) {
      console.error('Error creating task:', error);
      setFormError(error instanceof Error ? error.message : 'Failed to create task');
    } finally {
      setIsSubmitting(false);
    }
  };

  const handleToggleCompletion = async (taskId: string) => {
    try {
      const updatedTask = await taskService.toggleTaskCompletion(taskId);
      setTasks(prevTasks => prevTasks.map(task =>
        task.id === taskId ? updatedTask : task
      ));
    } catch (error) {
      console.error('Error toggling task completion:', error);
    }
  };

  const handleDeleteTask = async (taskId: string) => {
    try {
      await taskService.deleteTask(taskId);
      setTasks(prevTasks => prevTasks.filter(task => task.id !== taskId));
    } catch (error) {
      console.error('Error deleting task:', error);
    }
  };

  const handleUpdateTask = async (taskId: string, newTitle: string, newDescription: string) => {
    try {
      const updatedTask = await taskService.updateTask(taskId, { title: newTitle, description: newDescription });
      setTasks(prevTasks => prevTasks.map(task =>
        task.id === taskId ? updatedTask : task
      ));
    } catch (error) {
      console.error('Error updating task:', error);
    }
  };

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="animate-spin rounded-full h-10 w-10 border-t-2 border-b-2 border-blue-500"></div>
      </div>
    );
  }

  return (
    <ProtectedRoute>
      <div className="min-h-screen bg-gray-50">
        <AppHeader />
        <div className="py-8">
          <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8">
            <div className="bg-white shadow overflow-hidden sm:rounded-lg">
              <div className="px-4 py-5 sm:px-6 border-b border-gray-200">
                <div className="flex justify-between items-center">
                  <h2 className="text-xl font-semibold text-gray-800">My Tasks</h2>
                  <button
                    onClick={() => setShowForm(!showForm)}
                    className="inline-flex items-center px-4 py-2 border border-transparent text-sm font-medium rounded-md shadow-sm text-white bg-blue-600 hover:bg-blue-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-blue-500"
                  >
                    {showForm ? 'Cancel' : '+ Add Task'}
                  </button>
                </div>

                {showForm && (
                  <div className="mt-4 space-y-4">
                    {formError && (
                      <div className="rounded-md bg-red-50 p-4">
                        <p className="text-sm text-red-800">{formError}</p>
                      </div>
                    )}
                    
                    <div>
                      <label htmlFor="title" className="block text-sm font-medium text-gray-700">
                        Title *
                      </label>
                      <input
                        type="text"
                        id="title"
                        value={title}
                        onChange={(e) => setTitle(e.target.value)}
                        className="mt-1 block w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-blue-500 focus:border-blue-500 sm:text-sm text-black"
                        placeholder="Enter task title"
                        disabled={isSubmitting}
                      />
                    </div>

                    <div>
                      <label htmlFor="description" className="block text-sm font-medium text-gray-700">
                        Description
                      </label>
                      <textarea
                        id="description"
                        value={description}
                        onChange={(e) => setDescription(e.target.value)}
                        rows={3}
                        className="mt-1 block w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-blue-500 focus:border-blue-500 sm:text-sm text-black"
                        placeholder="Enter task description (optional)"
                        disabled={isSubmitting}
                      />
                    </div>

                    <div className="flex space-x-3">
                      <button
                        type="button"
                        onClick={() => {
                          console.log('Add Task button clicked!');
                          console.log('Title:', title);
                          console.log('Description:', description);
                          handleAddTask();
                        }}
                        disabled={isSubmitting || !title}
                        className="inline-flex items-center px-4 py-2 border border-transparent text-sm font-medium rounded-md shadow-sm text-white bg-blue-600 hover:bg-blue-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-blue-500 disabled:opacity-50"
                      >
                        {isSubmitting ? 'Adding...' : 'Add Task'}
                      </button>
                      <button
                        type="button"
                        onClick={() => {
                          setShowForm(false);
                          setTitle('');
                          setDescription('');
                          setFormError('');
                        }}
                        className="inline-flex items-center px-4 py-2 border border-gray-300 text-sm font-medium rounded-md shadow-sm text-gray-700 bg-white hover:bg-gray-50 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-blue-500"
                        disabled={isSubmitting}
                      >
                        Cancel
                      </button>
                    </div>
                  </div>
                )}
              </div>

              <div className="px-4 py-5 sm:p-6">
                <TaskFilter onFilterChange={setFilter} />

                <div className="mt-4">
                  <TaskList
                    tasks={filteredTasks}
                    onToggleCompletion={handleToggleCompletion}
                    onDelete={handleDeleteTask}
                    onUpdate={handleUpdateTask}
                  />
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </ProtectedRoute>
  );
}
