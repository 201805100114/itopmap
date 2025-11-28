import mock from './mockAdapter';

import './articles';
import './ecommerce';

mock.onAny().passThrough();
