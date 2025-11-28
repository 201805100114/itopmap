import mock from '../mockAdapter';

// third-party
import { add, sub } from 'date-fns';
import { Chance } from 'chance';
import product9 from '@/assets/images/e-commerce/building.jpg';
import product1 from '@/assets/images/e-commerce/road.png';
import product2 from '@/assets/images/e-commerce/urbanwater.png';
import product3 from '@/assets/images/e-commerce/urbangreenspace.png';
import product4 from '@/assets/images/e-commerce/building.jpg';
import product5 from '@/assets/images/e-commerce/customproduct.png';
import product6 from '@/assets/images/e-commerce/urbanvacantland.png';
import product7 from '@/assets/images/e-commerce/agriculturalplots.png';
import product8 from '@/assets/images/e-commerce/tobaccoplants.png';

//Types
import type { Products } from '@/types/ecommerce/index';

const chance = new Chance();
// products list
const products: Products[] = [
  //id:1 为定制产品
    {
    id: 1,
    image: product5,
    name: "RemoteSensingInformationProduct Customization",
    state:'New',
    description: 'StoreDetails-Customized',
    rating: chance.floating({ min: 0.1, max: 5.0 }),
    markdownPath: '/assets/productdetails/遥感信息产品-定制',
    discount: 40,
    salePrice: 350,
    offerPrice: 310,
    gender: 'male',
    standards: ['语义分割'],
    categories: 'Remote Sensing Information Products',
    colors: ['error', 'warning', 'primary', 'secondary'],
    popularity: chance.natural(),
    date: chance.natural(),
    created: sub(new Date(), { days: 8, hours: 6, minutes: 20 }),
    isStock: true,
    qty: 1,
    inventory: '957+',
  },
  {
    id: 2,
    image: product2,
    name: "UrbanWater extraction",
    state:'New',
    description: 'StoreDetails-UrbanWater',
    rating: chance.floating({ min: 0.1, max: 5.0 }),
    markdownPath: '/assets/productdetails/产品介绍-城市水体提取',
    discount: 10,
    salePrice: 89,
    offerPrice: 81,
    gender: 'kids',
    categories: 'Water',
    colors: ['primary200', 'success', 'secondary200', 'warning'],
    popularity: chance.natural(),
    date: chance.natural(),
    created: sub(new Date(), { days: 10, hours: 8, minutes: 69 }),
    isStock: false,
    qty: 1,
    inventory: '957+'
  },
  {
    id: 3,
    image: product3,
    name: "UrbanGreenLand extraction",
    description: 'StoreDetails-UrbanGreenLand',
    rating: chance.floating({ min: 0.1, max: 5.0 }),
    markdownPath: '/assets/productdetails/产品介绍-城市绿地提取',
    discount: 40,
    salePrice: 90,
    offerPrice: 50,
    gender: 'male',
    categories: 'GreenLand',
    colors: ['primary200', 'primary'],
    popularity: chance.natural(),
    date: chance.natural(),
    created: sub(new Date(), { days: 4, hours: 9, minutes: 50 }),
    isStock: true,
    qty: 1,
    inventory: '957+',
    state:'Available for Purchase'
  },
  {
    id: 4,
    image: product4,
    // name: chance.name(),
    name: "UrbanBuilding extraction",
    description: 'StoreDetails-UrbanBuilding',
    rating: chance.floating({ min: 0.1, max: 5.0 }),
    markdownPath: '/assets/productdetails/产品介绍-城市建筑提取',
    discount: 7,
    salePrice: 36,
    offerPrice: 29,
    gender: 'kids',
    categories: 'Building',
    colors: ['error', 'warning', 'warning'],
    popularity: chance.natural(),
    date: chance.natural(),
    created: sub(new Date(), { days: 7, hours: 6, minutes: 45 }),
    isStock: false,
    qty: 1,
    inventory: '957+',
    state:'Available for Purchase'
  },
  {
    id: 5,
    image: product1,
    // name: chance.name(),
    name: "UrbanRoad extraction",
    // description: chance.paragraph({ sentences: 2 }),
    description: 'StoreDetails-UrbanRoad',
    rating: chance.floating({ min: 0.1, max: 5.0 }),
    markdownPath: '/assets/productdetails/产品介绍-城市道路提取',
    discount: 55,
    salePrice: 350,
    offerPrice: 295,
    gender: 'male',
    categories: 'Road',
    colors: ['error', 'warning', 'primary', 'secondary'],
    popularity: chance.natural(),
    date: chance.natural(),
    created: sub(new Date(), { days: 8, hours: 6, minutes: 20 }),
    isStock: true,
    qty: 1,
    inventory: '957+',
    state:'Available for Purchase'
  },
  {
    id: 6,
    image: product6,
    // name: chance.name(),
    name: "UrbanSpace extraction",
    description: 'StoreDetails-UrbanSpace',
    rating: chance.floating({ min: 0.1, max: 5.0 }),
    markdownPath: '/assets/productdetails/产品介绍-城市空地提取',
    discount: 13,
    salePrice: 99,
    offerPrice: 86,
    gender: 'female',
    categories: 'Space',
    colors: ['primary', 'warning'],
    popularity: chance.natural(),
    date: chance.natural(),
    created: add(new Date(), { days: 6, hours: 10, minutes: 0 }),
    isStock: true,
    qty: 1,
    inventory: '957+',
    state:'Available for Purchase'
  },
  {
    id: 7,
    image: product7,
    // name: chance.name(),
    name: "AgriculturalPlot extraction",
    description: 'StoreDetails-AgriculturalPlot',
    rating: chance.floating({ min: 0.1, max: 5.0 }),
    markdownPath: '/assets/productdetails/产品介绍-农业地块提取',
    discount: 13,
    salePrice: 85,
    offerPrice: 72,
    gender: 'male',
    categories: 'AgriculturalPlot',
    colors: ['error', 'secondary', 'primary', 'warning'],
    popularity: chance.natural(),
    date: chance.natural(),
    created: add(new Date(), { days: 14, hours: 1, minutes: 55 }),
    isStock: false,
    qty: 1,
    inventory: '957+',
    state:'Available for Purchase'
  },
  {
    id: 8,
    image: product8,
    // name: chance.name(),
    name: "TobaccoPlant extraction",
    description: 'StoreDetails-TobaccoPlant',
    rating: chance.floating({ min: 0.1, max: 5.0 }),
    markdownPath: '/assets/productdetails/产品介绍-烟苗植株提取',
    discount: 9,
    salePrice: 100,
    offerPrice: 91,
    gender: 'female',
    categories: 'Tobacco',
    colors: ['darkMain', 'primary', 'successDark'],
    popularity: chance.natural(),
    date: chance.natural(),
    created: sub(new Date(), { days: 0, hours: 11, minutes: 10 }),
    isStock: true,
    qty: 1,
    inventory: '999+',
    state:'Available for Purchase'
  }
];

// ==============================|| MOCK SERVICES ||============================== //

// mock.onGet('/api/products/list').reply(200, { products });
mock.onGet('/api/products/list').reply(() => {
  return [200, products];
});

export default products;