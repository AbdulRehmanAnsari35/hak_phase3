import { Task } from '../lib/types';
import { apiClient } from '../lib/api';

// Task service implementing the TaskServiceInterface
class TaskService {
  // Get all tasks for the current user
  async getAllTasks(): Promise<Task[]> {
    try {
      return await apiClient.getTasks();
    } catch (error) {
      console.error('Error fetching tasks:', error);
      throw error;
    }
  }

  // Create a new task for the current user
  async createTask(taskData: Omit<Task, 'id' | 'userId' | 'createdAt' | 'updatedAt'>): Promise<Task> {
    try {
      return await apiClient.createTask(taskData);
    } catch (error) {
      console.error('Error creating task:', error);
      throw error;
    }
  }

  // Update a task for the current user
  async updateTask(id: string, taskData: Partial<Omit<Task, 'id' | 'userId'>>): Promise<Task> {
    try {
      return await apiClient.updateTask(id, taskData);
    } catch (error) {
      console.error(`Error updating task ${id}:`, error);
      throw error;
    }
  }

  // Delete a task for the current user
  async deleteTask(id: string): Promise<boolean> {
    try {
      return await apiClient.deleteTask(id);
    } catch (error) {
      console.error(`Error deleting task ${id}:`, error);
      throw error;
    }
  }

  // Toggle task completion status
  async toggleTaskCompletion(id: string): Promise<Task> {
    try {
      return await apiClient.toggleTaskCompletion(id);
    } catch (error) {
      console.error(`Error toggling task completion ${id}:`, error);
      throw error;
    }
  }
}

export const taskService = new TaskService();