import { defineStore } from 'pinia';
// project imports
import axios from '@/utils/axios';
// types
import type { ArticleStateProps } from '@/types/earticles/index';
import { filter, map, sum } from 'lodash';
export const useEartStore = defineStore({
  id: 'earticles',
  state: (): ArticleStateProps => ({
    articles: [],
    category: [],
    isFormValid: false,
    selectedArticleDetails: '',
    getMarkdownPathById: '',
  }),
  getters: {},
  actions: {
    async fetchArticles() {
      try {
        const data = await axios.get('/articles/list');
        this.articles = data.data;
      } catch (error) {
        alert(error);
        console.log(error);
      }
    },
    async incrementArticleView(articleId: number) {
      try {
        const res = await axios.post(`/articles/${articleId}/view`);
        const payload = res.data?.data ?? res.data;
        if (!payload?.id) {
          return;
        }
        const idx = this.articles.findIndex((article) => article.id === payload.id);
        if (idx !== -1) {
          this.articles[idx] = { ...this.articles[idx], ...payload };
        }
      } catch (error) {
        console.error('Error incrementing article view:', error);
      }
    },
    async rateArticle(articleId: number, rating: number) {
      try {
        const res = await axios.post(`/articles/${articleId}/rate`, { rating });
        const payload = res.data?.data ?? res.data;
        if (!payload?.id) {
          return;
        }
        const idx = this.articles.findIndex((article) => article.id === payload.id);
        if (idx !== -1) {
          this.articles[idx] = { ...this.articles[idx], ...payload };
        }
      } catch (error) {
        console.error('Error rating article:', error);
      }
    },

    async getMarkdownPathById(articleId:number) {
      if (!this.articles) {
        return '';
      }
      const normalizedArticleId = typeof articleId === 'string' ? parseInt(articleId, 10) : articleId;
      const article = this.articles.find(p => p.id === normalizedArticleId);
      return article ? article.markdownPath : '';
    },

    async loadMarkdownContent(markdownPath:string) {
      try {
        const isMarkdown = markdownPath.toLowerCase().endsWith('.md');
        const response = await axios.get(`${markdownPath}`, isMarkdown ? { baseURL: '' } : undefined);
        // 更新 selectedProductDetails，v-md-editor 会自动渲染 Markdown 内容
        this.selectedArticleDetails = response.data;
      } catch (error) {
        console.error('Error loading markdown:', error);
        this.selectedArticleDetails = '';
      }
    },

    //select category
    SelectCategory(items: any) {
      this.category = items;
    },

    //验证信息是否完整
    setFormValidation(isValid: boolean) {
      this.isFormValid = isValid;
    },
  }
});
