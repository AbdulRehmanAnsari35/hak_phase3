import { useState } from 'react';

type FilterOption = 'all' | 'active' | 'completed';

interface TaskFilterProps {
  onFilterChange: (filter: FilterOption) => void;
}

const TaskFilter: React.FC<TaskFilterProps> = ({ onFilterChange }) => {
  const [selectedFilter, setSelectedFilter] = useState<FilterOption>('all');

  const handleFilterClick = (filter: FilterOption) => {
    setSelectedFilter(filter);
    onFilterChange(filter);
  };

  return (
    <div className="flex space-x-2 mb-4">
      <button
        onClick={() => handleFilterClick('all')}
        className={`px-3 py-1 text-sm rounded-md ${
          selectedFilter === 'all'
            ? 'bg-blue-500 text-white'
            : 'bg-gray-200 text-gray-700 hover:bg-gray-300'
        }`}
      >
        All
      </button>
      <button
        onClick={() => handleFilterClick('active')}
        className={`px-3 py-1 text-sm rounded-md ${
          selectedFilter === 'active'
            ? 'bg-blue-500 text-white'
            : 'bg-gray-200 text-gray-700 hover:bg-gray-300'
        }`}
      >
        Active
      </button>
      <button
        onClick={() => handleFilterClick('completed')}
        className={`px-3 py-1 text-sm rounded-md ${
          selectedFilter === 'completed'
            ? 'bg-blue-500 text-white'
            : 'bg-gray-200 text-gray-700 hover:bg-gray-300'
        }`}
      >
        Completed
      </button>
    </div>
  );
};

export default TaskFilter;