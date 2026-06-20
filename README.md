# PacMan

一个使用 `pygame` 编写的吃豆人小游戏。

## 功能

- 菜单、游戏中、暂停、失败、单关胜利、全部通关状态
- 多关卡系统
- 随机生成指定数量的 `FrightFruit`
- 吃到 `FrightFruit` 后幽灵进入短暂的 `SCARED` 状态
- 通关后显示累计得分

## 运行

先确保已经安装 `pygame`：

```bash
pip install pygame
```

从项目根目录运行：

```bash
python3 -m src.main1
```

也可以直接运行：

```bash
python3 src/main1.py
```

## 操作

- 方向键：移动
- `SPACE`：开始、暂停、进入下一关或返回菜单
- `R`：重开当前关
- `ESC`：退出游戏

## 项目结构

```text
assets/          游戏图片和音乐资源
src/             游戏源码
src/states/      游戏状态模块
tests/           本地测试文件
```

## 主要配置

关卡配置位于 `src/settings.py` 的 `LEVELS` 中，可以调整每一关的地图、幽灵数量、特殊果实数量、玩家速度和幽灵速度。
