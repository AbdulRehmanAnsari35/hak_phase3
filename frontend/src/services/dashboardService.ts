import { Task } from '../lib/types';
import { taskService } from './taskService';

// Dashboard service for calculating statistics
class DashboardService {
  // Get dashboard statistics for the current user
  async getDashboardStats(): Promise<{
    totalTasks: number;
    completedTasks: number;
    pendingTasks: number;
    completionRate: number;
  }> {
    try {
      const tasks = await taskService.getAllTasks();
      
      const totalTasks = tasks.length;
      const completedTasks = tasks.filter(task => task.completed).length;
      const pendingTasks = totalTasks - completedTasks;
      const completionRate = totalTasks > 0 ? Math.round((completedTasks / totalTasks) * 100) : 0;
      
      return {
        totalTasks,
        completedTasks,
        pendingTasks,
        completionRate
      };
    } catch (error) {
      console.error('Error getting dashboard stats:', error);
      return {
        totalTasks: 0,
        completedTasks: 0,
        pendingTasks: 0,
        completionRate: 0
      };
    }
  }
}

export const dashboardService = new DashboardService();