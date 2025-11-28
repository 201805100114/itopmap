
export interface ApiResponse<T = any> {
    status: string;
    msg?: string;
    user?: T;
}

export interface OptionItem {
  id: number;
  name: string;
  description?: string | null;
  created_at: string;
}