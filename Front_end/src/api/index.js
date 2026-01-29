// appfront/src/api/index.js
import Vue from 'vue'
import Axios from 'axios'
import store from "@/store/index";
 
const axiosInstance = Axios.create({
    withCredentials: true
})

 
// 通过拦截器处理csrf问题，这里的正则和匹配下标可能需要根据实际情况小改动
// axiosInstance.interceptors.request.use((config) => {

    
//     return config
// })
 

// let getCookie = function (cookie) {
//   let reg = /csrftoken=([\w]+)[;]?/g
//   return reg.exec(cookie)[1]
// }






axiosInstance.interceptors.request.use(
    // function(config) {
    //   const token = this.$store.getters.token2
     
    //   config.headers['Authorization'] = 'JWT';
    //   config.headers.common['Authorization']= 'JWT';
    //   return config;
    // },

    (config) => {
      // do something before request is sent
  
    
        // let each request carry token
        // ['X-Token'] is a custom headers key
        // please modify it according to the actual situation
        console.log('aaaa')
        config.headers['token'] =store.getters.token2
        config.headers['user_id'] =store.getters.user_id
        // config.headers['X-Token'] = 'JWT'
        // config.headers.token='564645'
       
        
    
      return config
    },
    (error) => {
      // do something with request error
      console.log(error) // for debug
      return Promise.reject(error)
    }
    //   if (token) { 
    //     config.headers.Authorization = `JWT ${token}`;}
    //   return config;
    // },
    // function(error) {
    //   // Do something with request error
    //   return Promise.reject(error);
    // }
  );







axiosInstance.interceptors.response.use(
    response => {
        return response
    },
    error => {
        return Promise.reject(error)
    }
)






 
Vue.prototype.axios = axiosInstance
 
export default axiosInstance