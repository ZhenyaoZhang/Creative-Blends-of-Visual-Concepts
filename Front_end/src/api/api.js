// appfront/src/api/api.js
import axiosInstance from './index'
 
const axios = axiosInstance

const baseUrl='http://localhost:8000/'

export const get_info_concern_search_gpt = (formParameter) => {return axios.get(baseUrl+`info_concern_search_gpt/`, {params:{gpt_search:formParameter }})}
export const get_gpt_Entity2 = (formParameter) => {return axios.get(baseUrl+`gpt_Entity2/`, {params:{gpt_search:formParameter }})}
export const get_magicmix = (imageName,magicmixPrompt,file_name) => {return axios.get(baseUrl+`magicmix/`, {params:{imageName:imageName,magicmixPrompt:magicmixPrompt,file_name:file_name }})}


export const blended = (imageName,magicmixPrompt,file_name) => {return axios.get(baseUrl+`blended/`, {params:{imageName:imageName,magicmixPrompt:magicmixPrompt,file_name:file_name }})}


export const get_object1_and_object2 = (object1,object2,mode) => {return axios.get(baseUrl+`object1_and_object2/`, {params:{object1:object1,object2:object2,mode:mode }})}

export const get_object_common = (object1,common1,object2,common2) => {return axios.get(baseUrl+`object_common/`, {params:{Object1:object1,Common1:common1,Object2:object2,Common2:common2 }})}


export const get_object_common2 = (Prompt1,ImageName1,img_mode) => {return axios.get(baseUrl+`DALLE_Start/`, {params:{Prompt1:Prompt1,ImageName1:ImageName1,Img_mode:img_mode }})}

export const get_clip_similarity = (EntityArrayA,EntityArrayB) => {return axios.get(baseUrl+`Clip_Similarity/`, {params:{EntityArrayA:EntityArrayA,EntityArrayB:EntityArrayB }})}

export const get_spacy22 = (sentence) => {return axios.get(baseUrl+`get_spacy/`, {params:{sentence:sentence}})}

export const get_object1_reason_att = (object1,concept1) => {return axios.get(baseUrl+`object1_reason_att/`, {params:{object1:object1,concept1:concept1 }})}

export const get_transfor = (EntityArrayA,EntityArrayB) => {return axios.get(baseUrl+`transfor/`, {params:{EntityArrayA:EntityArrayA,EntityArrayB:EntityArrayB }})}
