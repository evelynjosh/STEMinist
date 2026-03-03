export interface PreexistingMentor {
  name: string;
  email: string;
  role: 'mentor';
  stemId: string;
  career: string;
  location: string;
  organization: string;
  experienceYears: number;
  skills: string[];
  bio: string;
  availability: string;
}

export const PREEXISTING_MENTORS: PreexistingMentor[] = [
  {
    name: 'Dr. Aisha Thompson',
    email: 'aisha.thompson@steminist.org',
    role: 'mentor',
    stemId: 'STEM-MTR-1001',
    career: 'Data Scientist',
    location: 'New York',
    organization: 'Insight Analytics Lab',
    experienceYears: 8,
    skills: ['Python', 'Machine Learning', 'Pandas', 'Statistics', 'Data Analysis'],
    bio: 'Helps mentees build strong data fundamentals and ML project portfolios.',
    availability: 'Weeknights (Mon/Wed/Fri)'
  },
  {
    name: 'Mariana Lopez',
    email: 'mariana.lopez@steminist.org',
    role: 'mentor',
    stemId: 'STEM-MTR-1002',
    career: 'Software Engineer',
    location: 'San Francisco',
    organization: 'CloudScale Systems',
    experienceYears: 6,
    skills: ['Python', 'JavaScript', 'React', 'Node.js', 'API Design', 'Testing'],
    bio: 'Guides mentees on full-stack development, clean code, and interview prep.',
    availability: 'Weekends + Tue evenings'
  },
  {
    name: 'Priya Patel',
    email: 'priya.patel@steminist.org',
    role: 'mentor',
    stemId: 'STEM-MTR-1003',
    career: 'Research Scientist',
    location: 'Boston',
    organization: 'AI Research Institute',
    experienceYears: 9,
    skills: ['Deep Learning', 'TensorFlow', 'Python', 'Research Methods', 'Publishing'],
    bio: 'Supports students in research writing, paper reading, and model experimentation.',
    availability: 'Thu/Fri evenings'
  },
  {
    name: 'Lina Chen',
    email: 'lina.chen@steminist.org',
    role: 'mentor',
    stemId: 'STEM-MTR-1004',
    career: 'DevOps Engineer',
    location: 'Remote',
    organization: 'InfraWorks',
    experienceYears: 7,
    skills: ['AWS', 'Docker', 'Kubernetes', 'CI/CD', 'Terraform', 'Cloud Security'],
    bio: 'Mentors on deployment pipelines, cloud architecture, and production readiness.',
    availability: 'Flexible (Remote Sessions)'
  },
  {
    name: 'Sofia Garcia',
    email: 'sofia.garcia@steminist.org',
    role: 'mentor',
    stemId: 'STEM-MTR-1005',
    career: 'Product Manager',
    location: 'New York',
    organization: 'Nova Product Studio',
    experienceYears: 5,
    skills: ['Product Strategy', 'User Research', 'Roadmapping', 'Stakeholder Management'],
    bio: 'Coaches mentees on product thinking, requirement writing, and leadership skills.',
    availability: 'Mon/Thu evenings'
  }
];
