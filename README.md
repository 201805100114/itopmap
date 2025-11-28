## 代码分支说明
**master** - 稳定分支，用于部署，管理员可推送，普通成员推送代码需要和管理员进行代码评审

**fixbug** - 修复bug的分支，修复成功测试通过后提Merge请求通知管理员审核代码。

**feature** - 添加新特性的分支，验证一些新功能。

## 规范
1. 一般不要轻易修改src\components已有的组件。
2. 样式尽量参考模板自带的样式定义，基本不用自己实现。

## 备注

**微信登录功能仅在线上https://www.itopmap.com 可用（检查SSL证书是否处于有效期内，失效需重新配置，网站用到的所有域名均需配置SSL），本地环境跨域无法使用，如需配置本地https请关闭防火墙修改vite.config.ts。**

## 核心目录及文件
src/api
src/components
src/data
src/layouts
src/router
src/store
src/types
src/utils
src/views
src\config.ts
src\main.ts
src\serverconfig.ts
sslDevFiles
.env
tsconfig.json
tsconfig.vite-config.json
vite.config.ts