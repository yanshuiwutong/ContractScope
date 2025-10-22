const express = require('express');
const fs = require('fs');
const path = require('path');
const cors = require('cors');

const app = express();
const PORT = 3000;

app.use(cors()); // 允许跨域请求

// 提供 bugNums.json 数据
app.get('/api/bugNums', (req, res) => {
    const jsonPath = path.join(__dirname, 'data', 'bugNums.json');
    fs.readFile(jsonPath, 'utf8', (err, data) => {
        if (err) {
            console.error('读取 JSON 文件失败:', err);
            return res.status(500).json({ error: '读取 bugNums.json 出错' });
        }

        try {
            const jsonData = JSON.parse(data);
            res.json(jsonData);
        } catch (parseError) {
            console.error('JSON 解析错误:', parseError);
            res.status(500).json({ error: 'JSON 解析失败' });
        }
    });
});

app.listen(PORT, () => {
    console.log(`后端服务运行在 http://localhost:${PORT}`);
});
