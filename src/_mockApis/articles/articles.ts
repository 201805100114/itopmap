import mock from '../mockAdapter';
import { sub } from 'date-fns';
import { Chance } from 'chance';
//Types
import type { Articles } from '@/types/earticles/index';
import product1 from '@/assets/images/e-commerce/building.jpg';

import product2 from '@/assets/images/e-commerce/urbanwater.png';
import author1 from '@/assets/images/e-commerce/prod-7.jpg';

const chance = new Chance();
// products list
const articles: Articles[] = [
    {
      id: 1,
      image: product1,
      title: "城市空地提取",
      subtitle: '高度精准的城市空地轮廓分布信息',
      authorimg: author1,
      author: 'iTopMap',
      description: '高度精准的城市空地轮廓分布信息,准确识别城市范围内各类绿地，无论是广袤的公园、别致的花坛，还是绿化带，都能被高度精准地提取,准确识别城市范围内各类绿地，无论是广袤的公园、别致的花坛，还是绿化带，都能被高度精准地提取,准确识别城市范围内各类绿地，无论是广袤的公园、别致的花坛，还是绿化带，都能被高度精准地提取,准确识别城市范围内各类绿地，无论是广袤的公园、别致的花坛，还是绿化带，都能被高度精准地提取',
      rating: chance.floating({ min: 0.1, max: 5.0 }),
      categories: '遥感信息产品',
      keywords: '遥感,城市,空地,提取',
      created: '2023/3/14',
      visitors: 120,
      markdownPath: '/assets/articledetails/产品介绍-城市空地提取.md',

    } ,
    {
      id: 2,
      image: product2,
      title: "城市绿地提取",
      subtitle: '高度精准的城市绿地轮廓分布信息',
      authorimg: author1,
      author: 'iTopMap',
      description: '准确识别城市范围内各类绿地，无论是广袤的公园、别致的花坛，还是绿化带，都能被高度精准地提取',
      rating: chance.floating({ min: 0.1, max: 5.0 }),
      categories: '遥感信息产品',
      keywords: '遥感,绿地,提取',
      created: '2024/5/12',
      visitors: 240,
      markdownPath: '/assets/articledetails/产品介绍-城市水体提取.md',
    }
];

// ==============================|| MOCK SERVICES ||============================== //

mock.onGet('/api/articles/list').reply(() => {
    return [200, articles];
  });
  
  export default articles;