export type Role = 'mentor' | 'mentee';

export interface AppUser {
  uid: string;
  email: string;
  emailLower: string;
  role: Role;
}

export interface ChatMessage {
  id: string;
  senderId: string;
  senderRole: Role;
  text: string;
}
