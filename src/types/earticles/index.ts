export type Articles = {
  id: string | number | undefined;
  image?: string;
  title: string;
  subtitle?: string;
  authorimg?: string;
  author?: string;
  description: string;
  rating: number;
  categories: string;
  keywords: string;
  created: string | Date;
  new?: number;
  visitors: number;
  markdownPath: string;
    
}

export type Reviews = {
  id: string | number | undefined;
  rating: number; 
  review: string;
  date: Date | string;
  profile: {
    avatar: string;
    name: string;
    status: boolean;
  };
};
  

export interface ArticleStateProps {
  articles: Articles[];
  relatedArticles?: Articles[];
  category?: object | [] | String;
  reviews?: Reviews[];
  error?: object | string | null;
  isFormValid: boolean;
  selectedArticleDetails?: String;
  getMarkdownPathById?: String;
}