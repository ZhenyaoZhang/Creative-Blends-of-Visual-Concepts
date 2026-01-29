<template>
    <div v-if="visible" class="popup-wrapper">
      <div class="popup">
        <!-- 弹窗名称栏 -->
        <div class="popup-header">
          <span class="header-text" style="font-size: 24px; font-weight: bold;">Notice</span>
        </div>
        <!-- 弹窗的内容 -->
        <div class="popup-content">
          <div class="content-text" style="max-height: 300px; overflow-y: auto; font-size: 20px;">{{ content }}</div>
        </div>
        <!-- 关闭按钮 -->
        <div class="button-container">
          <button class="close-button" @click="closePopup">Confirm</button>
        </div>
      </div>
    </div>
  </template>
  
  <script>
  export default {
    props: {
      visible: {
        type: Boolean,
        default: false
      },
      content: {
        type: String,
        default: ''
      }
    },
    methods: {
      closePopup() {
        this.$emit('close');
      }
    }
  }
  </script>
  
  <style scoped>
  .popup-wrapper {
    position: fixed;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    display: flex;
    justify-content: center;
    align-items: center;
  }
  
  .popup {
    background: #fff;
    border-radius: 5px;
    box-shadow: 0 2px 10px rgba(0, 0, 0, 0.2); /* 添加阴影效果 */
    width: 400px; /* 固定宽度 */
    height: 180px; /* 固定高度 */
    overflow: hidden; /* 隐藏溢出内容 */
    border: 3px solid #ccc; /* 添加边框 */
  }
  
  .popup-header {
    background-color: #3a7de1; /* 设置弹窗名称栏背景色 */
    color: #fff; /* 设置文字颜色为白色 */
    padding: 10px 0; /* 设置内边距 */
    border-top-left-radius: 5px; /* 圆角边框 */
    border-top-right-radius: 5px; /* 圆角边框 */
    text-align: center; /* 文本居中显示 */
  }
  
  .header-text {
    display: inline-block;
  }
  
  .popup-content {
    text-align: center; /* 内容居中显示 */
    padding: 20px;
  }
  
  .content-text {
    display: inline-block;
  }
  
  .button-container {
    text-align: center; /* 按钮居中显示 */
    padding: 10px 0;
  }
  
  .close-button {
    background-color: #3a7de1;
    border: none;
    width: 120px; /* 设置按钮宽度为120像素 */
    height: 45px; /* 设置按钮高度为40像素 */
    padding: 8px 16px;
    border-radius: 4px;
    cursor: pointer;
    transition: background-color 0.3s ease; /* 添加过渡效果 */
    color: #fff; /* 设置按钮字体颜色为白色 */
    font-size: 18px; /* 设置按钮内字体大小为20像素 */
  }
  
  .close-button:hover {
    background-color: #ddd; /* 鼠标悬停时改变背景颜色 */
  }
  </style>
  