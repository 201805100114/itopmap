/**
 * 登录接口返回的 payload
 */
export interface LoginResponseData {
    jwt: string; // Casdoor 返回的 JWT Token
  }
  
  /**
   * 通用 API 响应结构
   * - 适用于 /signin、/logout 等接口
   */
  export interface AuthApiResponse<T = any> {
    status: 'ok' | 'error';
    msg?: string;
    data?: T;
  }
  