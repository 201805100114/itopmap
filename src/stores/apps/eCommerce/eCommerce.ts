import { defineStore } from 'pinia';
// project imports
import axios from '@/utils/axios';
// types
import type { ProductStateProps } from '@/types/ecommerce/index';
import { filter, map, sum } from 'lodash';
export const useEcomStore = defineStore({
  id: 'eCommerce',
  state: (): ProductStateProps => ({
    products: [],
    cart: [],
    gender: '',
    category: [],
    price: '',
    subTotal: 0,
    discount: 5,
    total: 0,
    addresses: [],
    isModelFormValid: false,
    isRoiFormValid: false,
    selectedProductDetails: '',
    userSubmittedOrderRoiArea: null,
    selectedDateRange: null,
    selectedModelType: null,
    selectedModelValue: null,
    additionalRequirement: '',
    paymentMethod: '',
    lastOrderId: null,
    shippingName: '',
    shippingPhone: '',
    shippingEmail: '',
    shippingAddress: '',
    invoiceTitle: '',
    invoiceTaxId: '',
    CurrentProductID:null,
  }),
  getters: {},
  actions: {
    // Fetch Customers from action
    async fetchProducts() {
      try {
        const res = await axios.get('/products/list');
        this.products = res.data?.data ?? res.data ?? [];
      } catch (error) {
        alert(error);
        console.log(error);
      }
    },
    async recordProductView(productId: number) {
      try {
        const res = await axios.post(`/products/${productId}/view`);
        const updated = res.data?.data;
        if (updated) {
          const idx = this.products.findIndex((p: any) => p.id === productId);
          if (idx !== -1) {
            this.products[idx] = { ...this.products[idx], ...updated };
          }
        }
        return updated;
      } catch (error) {
        console.warn('Failed to record product view:', error);
        return null;
      }
    },
    // Fetch Customers from addresses
    async fetchAddress() {
      try {
        const data = await axios.get('/address/list');
        this.addresses = data.data;
      } catch (error) {
        alert(error);
        console.log(error);
      }
    },
    // 
    async updateid(productId: number) {
      this.CurrentProductID = productId;
    },
    //根据产品id获取主路径
    async getMarkdownPathById(productId:number) {
      if (!this.products) {
        return '';
      }
      const normalizedProductId = typeof productId === 'string' ? parseInt(productId, 10) : productId;
      const product = this.products.find(p => p.id === normalizedProductId);
      console.log(product?.markdownPath,'260124');
      return product ? product.markdownPath : '';
    },
    //产品的md介绍文件的路径获取产品内容
    async getProductDetailContent(productId: number | string, language: string) {
      if (!this.products || this.products.length === 0) {
        await this.fetchProducts();
      }
      const normalizedProductId = typeof productId === 'string' ? parseInt(productId, 10) : productId;
      const product = this.products.find((p) => p.id === normalizedProductId);
      if (!product) {
        this.selectedProductDetails = '';
        return '';
      }

      const markdownPath = product.markdownPath || '';
      if (!markdownPath) {
        this.selectedProductDetails = '';
        return '';
      }

      const languageSuffix = language === 'en' ? '.en.md' : '.zh.md';
      const resolvedPath = markdownPath.toLowerCase().endsWith('.md')
        ? markdownPath
        : `${markdownPath}${languageSuffix}`;
      await this.loadMarkdownContent(resolvedPath);
      return this.selectedProductDetails || '';
    },
    async loadMarkdownContent(markdownPath:string) {
      try {
        console.log(markdownPath,'260124-3');
        const isMarkdown = markdownPath.toLowerCase().endsWith('.md');
        const response = await axios.get(`${markdownPath}`, isMarkdown ? { baseURL: '' } : undefined);
        // 更新 selectedProductDetails，v-md-editor 会自动渲染 Markdown 内容
        this.selectedProductDetails = response.data;
      } catch (error) {
        console.error('Error loading markdown:', error);
        this.selectedProductDetails = '';
      }
    },
    //select gender
    SelectGender(items: any) {
      this.gender = items;
    },
    //select category
    SelectCategory(items: any) {
      this.category = items;
    },
    //AddToCart
    AddToCart(item: any) {
      const product = item;
      this.cart = [...this.cart, product];
    },
    //验证信息是否完整
    ModelFormValidation(isValid: boolean) {
      this.isModelFormValid = isValid;
    },
    RoiFormValidation(isValid: boolean) {
      this.isRoiFormValid = isValid;
    },
    setSelectedDateRange(range: any) {
      this.selectedDateRange = range;
    },
    setSelectedModel(type: string, value: string) {
      this.selectedModelType = type;
      this.selectedModelValue = value;
    },
    clearSelectedModel() {
      this.selectedModelType = null;
      this.selectedModelValue = null;
    },
    setAdditionalRequirement(text: string) {
      this.additionalRequirement = text;
    },
    setPaymentMethod(method: string) {
      this.paymentMethod = method;
    },
    setShippingInfo(payload: { name?: string; phone?: string; email?: string; address?: string }) {
      if (payload.name !== undefined) this.shippingName = payload.name;
      if (payload.phone !== undefined) this.shippingPhone = payload.phone;
      if (payload.email !== undefined) this.shippingEmail = payload.email;
      if (payload.address !== undefined) this.shippingAddress = payload.address;
    },
    setInvoiceInfo(payload: { title?: string; taxId?: string }) {
      if (payload.title !== undefined) this.invoiceTitle = payload.title;
      if (payload.taxId !== undefined) this.invoiceTaxId = payload.taxId;
    },
    setLastOrderId(orderId: string | number | null) {
      this.lastOrderId = orderId;
    },
    clearOrderDraft() {
      this.selectedDateRange = null;
      this.selectedModelType = null;
      this.selectedModelValue = null;
      this.additionalRequirement = '';
      this.paymentMethod = '';
    },
    //qty
    incrementQty(item: any) {
      const productId = item;
      const updateCart = map(this.cart, (product: any) => {
        if (product.id === productId) {
          return {
            ...product,
            qty: product.qty + 1
          };
        }
        return product;
      });
      this.cart = updateCart;
      this.subTotal = sum(this.cart.map((product: any) => product.salePrice * product.qty));
      this.discount = Math.round(this.subTotal * (5 / 100));
      this.total = this.subTotal - this.discount;
    },
    //qty
    decrementQty(item: any) {
      const productId = item;
      const updateCart = map(this.cart, (product: any) => {
        if (product.id === productId) {
          return {
            ...product,
            qty: product.qty - 1
          };
        }
        return product;
      });
      this.cart = updateCart;
      this.subTotal = sum(this.cart.map((product: any) => product.salePrice * product.qty));
      this.subTotal = sum(this.cart.map((product: any) => product.salePrice * product.qty));
      this.discount = Math.round(this.subTotal * (5 / 100));
      this.total = this.subTotal - this.discount;
    },
    // delete Cart
    deleteCart(item: any) {
      const updateCart = filter(this.cart, (p) => p.id !== item);
      this.cart = updateCart;
    },
    //subtotal
    getsubTotal() {
      this.subTotal = sum(this.cart.map((product: any) => product.salePrice * product.qty));
    },
    //total
    getTotal() {
      this.total = this.subTotal - this.discount;
    },
    //discount
    getDiscount() {
      this.discount = Math.round(this.subTotal * (5 / 100));
    }
  }
});
