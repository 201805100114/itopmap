// // 需要在服务器配置好 FTP 服务器。
// const FtpDeploy = require("ftp-deploy");
// const ftpDeploy = new FtpDeploy();

// const config = {
//   user: "itopmap",        // FTP 用户名
//   password: "itopmap@cdut",    // FTP 密码
//   host: "162.14.78.123",       // FTP 服务器 IP 或域名
//   port: 21,                     // FTP 默认端口
//   localRoot: __dirname + "/dist",
//   remoteRoot: "C:/website",
//   include: ["*", "**/*"],
//   passiveMode: true,
// };

// ftpDeploy.deploy(config).then(() => console.log("Deployed!"));