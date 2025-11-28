export interface UserInfo {
    data: {
    id: string;
    name: string;
    email: string;
    avatar?: string;
    role?: string;
    }
  }
  
  export interface ApiResponse<T = any> {
    status: string;
    msg?: string;
    user?: T;
  }
  