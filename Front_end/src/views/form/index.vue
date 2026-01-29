<template>
  <div id="container">
    <!-- 添加遮罩层 -->
    <div v-if="isLoading" class="mask" ><Loading v-if="isLoading" /></div>
    <div v-if="popupVisible" class="mask" ><Popup :visible="popupVisible" :content="popupContent" @close="closePopup" /></div>
    <div id="left-pane">
      <template>
        <div class="top21" style="display: flex; align-items: flex-start;text-align: left; justify-content: flex-start;">
    <h2 style="font-size: 24px;margin-left: 0vh;">Creative Blends</h2>
    
    </div>
   
  <div class="container2">

<div class="container" style=" margin: 0 auto;">
  <div class="top1" style="margin-top: 10px;   ">


    <div class="top22" style="display: flex; align-items: flex-start; justify-content: flex-start;">
    <h2 style="font-size: 20px;width: 147px !important;">System Status:</h2>
    <el-input v-model="message" placeholder="System Status" style="width: 786px !important;margin-left:2vh;font-size: 18px" readonly disabled ></el-input>
    </div>

    <div class="top2" style="display: flex; align-items: flex-start; justify-content: flex-start;margin-top: 20px;">
    <h2 style="font-size: 20px;white-space: nowrap;">Input Phrase:</h2>
    <el-input v-model="inputText" placeholder="Please enter the sentence" style="width: 588px !important;margin-left:2vh;font-size: 18px"></el-input>
    <el-button @click="analyze_sentence" style="width:195px; margin-left: 2vh;font-size: 18px" size="big" type="primary">Analyze</el-button>
    </div>

    <div class="top3" style="margin-top: 10px;display: flex; align-items: flex-start; justify-content: flex-start;">
      <h2 style="font-size: 20px;width: 118px !important;" >Concept I：</h2>
  <el-select v-model="conceptA" placeholder="Select" style="width: 240px;" class="custom-select">
    <el-option v-for="(solution, index) in concepts" :key="index" :label="solution" :value="solution" style="font-size: 18px;"></el-option>
  </el-select>

  <h2 style="font-size: 20px;margin-left: 2vh;width: 118px !important;">Concept II：</h2>

    <el-select v-model="conceptB" placeholder="Select" style="width: 240px;" class="custom-select">
      <el-option v-for="(solution, index) in concepts" :key="index" :label="solution" :value="solution" style="font-size: 18px;"></el-option>
    </el-select>
    <el-button style="margin-left: 2vh; width:195px;font-size: 18px" type="primary" @click="submit">Inference</el-button>
    </div>

    </div>

</div>

    <div class="custom-tab-pane" >
      <el-tabs v-model="activeTab" >
        <el-tab-pane label="Object A" name="tab1" >
          <div class="text_container" >
          <el-table :data="conceptATableData" :row-style="{ height: '130px' }" v-if="conceptATableData.length > 2" ref="table1" :row-class-name="tableRowClassName" >
            <el-table-column label="Option" width="112px" >
              <template slot-scope="scope">
                <el-button size="small" :type="scope.$index === rowIndex ? 'success' : 'primary'"  circle @click="selectEntitya(scope.row,scope.$index)">
                  <i v-if="scope.$index === rowIndex" class="el-icon-check"></i>
        <!-- 非当前行时使用默认图标 -->
        <i v-else class="el-icon-plus"></i>
                </el-button>

                <el-button size="small" type="danger" icon="el-icon-edit" circle @click="toggleEditing(scope.row)"></el-button>

              </template>
            </el-table-column>

            <el-table-column prop="entity" label="Object" width="112px" label-align="center">

              <template slot-scope="scope">
    <div v-if="!scope.row.editing">
      {{ scope.row.entity }}
      <!-- <el-button size="mini" type="danger" icon="el-icon-edit" circle @click="toggleEditing(scope.row)"></el-button> -->
    </div>
    <el-input v-else v-model="scope.row.entity" size="mini" 
    @keyup.enter.native="toggleEditing(scope.row)"> <!-- 失去焦点时切换编辑状态 -->
    </el-input>
  </template>


            </el-table-column>

            <el-table-column prop="attributes" width="280px"   label-align="center" label="Attributes" v-if="!showFullTable[0]">
          
                <template slot-scope="scope">
        <div>
          <span v-for="(char, index) in scope.row.attributes.split(',')" :key="index">
            <el-tag type=" " style="margin-right: 5px;margin-top: 5px;">{{ char }}</el-tag>
          </span>
        </div>
      </template>
    

            </el-table-column>

            <el-table-column prop="reason" width="282px"  label-align="center" label="Reason" v-if="!showFullTable[0]"></el-table-column>
            <el-table-column prop="image" label="Image" width="169px" label-align="center" v-if="!showFullTable[0]">
              <!-- <template slot-scope="scope">
                <img :src="scope.row.image" alt="image" style="width: 100px; height: 100px;">
              </template> -->
              <template slot-scope="scope">
    <div v-if="!scope.row.image" >
      <el-button style="font-size: 18px; " size="mini" @click=" Dalle_Start2(scope.row.entity,scope.row)">Preview Gen</el-button>

    </div>
    <img v-else :src="scope.row.image" alt="image" style="width: 100px; height: 100px;">

  </template>
            </el-table-column>

            <!-- <el-table-column label="Operation" width="100">
              <template slot="header">
                <div style="text-align: center;">
                  <el-button type="text" @click="toggleTable(0)">{{ showFullTable[0] ? 'close' : 'more' }}</el-button>
                </div>
              </template>
            </el-table-column> -->
          </el-table>
          </div>

        </el-tab-pane>
        <el-tab-pane label="Object B" name="tab2">
          <div class="text_container">

          <el-table :data="conceptBTableData" :row-style="{ height: '130px'}" v-if="conceptBTableData.length > 2" ref="table2" :row-class-name="tableRowClassName2">
            <el-table-column label="Option" width="112px">
              <template slot-scope="scope">
                <el-button size="small" :type="scope.$index === rowIndex2 ? 'success' : 'primary'"  circle @click="selectEntityb(scope.row,scope.$index)">

                  <i v-if="scope.$index === rowIndex2" class="el-icon-check"></i>
        <!-- 非当前行时使用默认图标 -->
        <i v-else class="el-icon-plus"></i></el-button>

                <el-button size="small" type="danger" icon="el-icon-edit" circle @click="toggleEditing(scope.row)"></el-button>
              </template>
            </el-table-column>
            <el-table-column prop="entity" label="Object" width="112px" label-align="center">
              <template slot-scope="scope">
    <div v-if="!scope.row.editing">
      {{ scope.row.entity }}
      <!-- <el-button size="mini" type="danger" icon="el-icon-edit" circle @click="toggleEditing(scope.row)"></el-button> -->
    </div>
    <el-input v-else v-model="scope.row.entity" size="mini" 
    @keyup.enter.native="toggleEditing(scope.row)"> <!-- 失去焦点时切换编辑状态 -->
    </el-input>
  </template>

    </el-table-column>
    <el-table-column prop="attributes" width="280px" label-align="center" label="Attributes" v-if="!showFullTable[1]">

      
      <template slot-scope="scope">
        <div>
          <span v-for="(char, index) in scope.row.attributes.split(',')" :key="index">
            <el-tag type=" " style="margin-right: 5px;margin-top: 5px;">{{ char }}</el-tag>
          </span>
        </div>
      </template>


    </el-table-column>
    <el-table-column prop="reason" width="282px" label-align="center" label="Reason" v-if="!showFullTable[1]"></el-table-column>
    <el-table-column prop="image" label="Image" width="169px" label-align="center" v-if="!showFullTable[1]">

  <template slot-scope="scope">
    <div v-if="!scope.row.image">
      <el-button style="font-size: 18px; " size="mini" @click="Dalle_Start2(scope.row.entity,scope.row)">Preview Gen</el-button>
    </div>
    <img v-else :src="scope.row.image" alt="image" style="width: 100px; height: 100px;">

  </template>

            </el-table-column>
            <!-- <el-table-column label="operation" width="100">
              <template slot="header">
                <div style="text-align: center;">
                  <el-button type="text" @click="toggleTable(1)">{{ showFullTable[1] ? 'close' : 'more' }}</el-button>
                </div>
              </template>
            </el-table-column> -->
          </el-table>


          </div>
        </el-tab-pane>


        <el-tab-pane label="Image Fusion" name="tab3">

      <div class="container4" style="max-width: 1200px; margin: 0 auto;">

  <div class="right1" style="margin-top: 60px;   display: flex; align-items: flex-start; justify-content: flex-start;flex-direction: column;">

    <div class="right2" style="display: flex; margin-top: -40px;align-items: flex-start; justify-content: flex-start;">

      <h2 style=" white-space: nowrap;font-size: 18px;width: 108px;">Object A：</h2>
        <el-input v-model="selectedEntityA" placeholder="The selected Object A" class="input-with-select" disabled style="width: 246px;margin-left: 5px;font-size: 18px;"></el-input>
        <h2 style="margin-left: 20px; white-space: nowrap;font-size: 18px;width: 108px;">Object B：</h2>
        <el-input v-model="selectedEntityB" placeholder="The selected Object B" class="input-with-select" disabled style="width: 246px;margin-left: 5px;font-size: 18px; "></el-input>

        <el-button  style="margin-left: 2vh; margin-top: 0px;width: 195px;height: 40px;font-size: 18px;" type="primary"  @click="Similarity_Attribute">Connect</el-button>
    </div>

    <div class="right3" style="margin-top: 10px;display: flex; align-items: flex-start; justify-content: flex-start;">

      <h2 style=" white-space: nowrap;font-size: 18px;">Attribute 1：</h2>
      <el-select v-model="selectedAttributeA" placeholder="Select Attribute for Entity A" style="margin-left: 5px;width: 246px;">
        <el-option
          v-for="(attribute, index) in attributeA"
          :key="index"
          :label="attribute"
          :value="attribute"
          style="font-size: 18px;">
        </el-option>
      </el-select>

      <h2 style="margin-left: 20px; white-space: nowrap;font-size: 18px;">Attribute 2：</h2>
      <el-select v-model="selectedAttributeB" placeholder="Select Attribute for Entity B" style="margin-left: 5px;width: 246px;">
        <el-option
          v-for="(attribute, index) in attributeB"
          :key="index"
          :label="attribute"
          :value="attribute"
          style="font-size: 18px">
        </el-option>
      </el-select>
      <el-button style="margin-left: 2vh;margin-right: 0px;margin-top: 0px;width: 195px;height: 40px;font-size: 18px;" type="primary" @click="solusion">Prompt</el-button>
    </div>

    </div>

</div> 
    <div class="table-container">
    <el-table :data="tableData" style="width: 100%;margin-top: 30px;" :row-class-name="tableRowClassName3">

    <el-table-column label="Option" width="100%">
      <template slot-scope="scope">

        <el-button size="small" :type="scope.$index === rowIndex3 ? 'success' : 'primary'"  circle @click="handleSelect(scope.$index, scope.row)">
          <i v-if="scope.$index === rowIndex3" class="el-icon-check"></i>

        <i v-else class="el-icon-plus"></i></el-button>
      </template>

    </el-table-column>

    <el-table-column label="Prompt and Reason">
      <template slot-scope="scope">

        <div>{{ scope.row[0] }}</div>
        <div>{{ scope.row[1] }}</div>
      </template>
    </el-table-column>

  </el-table>
    </div>
    <div style="display: flex;align-items: center;">
      <el-button size="large" style="margin-left: 290px;margin-top: 10px;width:350px;font-size: 18px;" type="success"   @click="Dalle_Start">Generate Image</el-button>

  </div>

        </el-tab-pane>
      </el-tabs>
    </div>

  </div>
</template>

    </div>

    <div id="right-pane">
      <div id="top-pane">
        <div class="container3" ref="container">
          <div v-if="svgCreated" class="centered-text">
            Image Display Area
      </div>
        </div>
      </div>
      <div id="bottom-pane">
    <div style="display: flex;margin-left: 50px">
    <div   style="flex: 1;">  
     <div  id="app">
    <svg style="margin: -60px 0px 0px -60px;overflow: visible;" ref="svg" :width="450" :height="size"></svg>  
  </div>
    </div>
    <div  style="flex: 1;">
      <div  id="app2">
    <svg style="margin: -60px 0px 0px 0px;" ref="svg2" :width="450" :height="size"></svg> 
  </div>
    </div>
</div>
      </div>
    </div>
  </div>
</template>

<script>
import{ get_object1_and_object2,get_object_common,get_DALLE_Start,get_object_common2,get_clip_similarity,get_spacy22,get_object1_reason_att, get_transfor} from '../../api/api';
import * as d3 from 'd3';
import * as d3Sankey from 'd3-sankey';

import Popup from './component/Popup.vue';
import Loading from './component/Loading.vue';
import { ref, onMounted, onUnmounted } from 'vue';
export default {
  components: {
    Popup,
    Loading
  },
  data() {
    return {
      objectflag:false,
      sentimentO1:[0.1,0.2,0.3,0.4,0.5],
      sentimentO2:[0.6,0.7,0.8,0.9,1],
      sentimentA1:[0.1,0.2,0.3,0.4,0.5],
      sentimentA2:[0.6,0.7,0.8,0.9,1],
      svgCreated:true,//图片展示提示
      isLoading: false ,// 控制加载动画显示与隐藏的变量
      popupVisible: false,
      popupContent: '',
      img_mode:0,
      img_option:["Focus","Associate"],
      concept_net_use:true,
      url_1:require('@/assets/test/zuo.png'),
      url_2:require('@/assets/test/you.png'),
      url_11:require('@/assets/test/zuo1.png'),
      url_12:require('@/assets/test/zuo2.png'),
      url_21:require('@/assets/test/zuo1.png'),
      url_22:require('@/assets/test/you2.png'),

      message:'Show System Status',
      selectedEntityA_index:'',
      selectedEntityB_index:'',
      selectedAttributeA_index:'',
      selectedAttributeB_index:'',
      url_image_base:'http://127.0.0.1:8000/static/',
      inputText: '',
      concepts:'',
      conceptA: '',
      conceptB: '',
      conceptATableData: [],
      conceptBTableData: [],
      activeTab: 'tab1',
      selectedEntityA: '',
      selectedDataa: '',
      selectedEntityB: '',
      selectedDatab: '',
      selectedIndex: null, 
      showFullTable: [false, false],
      selectedAttributeA: '',
      selectedAttributeB: '',
      object_reason1:'',
      object_reason2:'',
      object_att1:'',
      object_att2:'',
      selectedSolusion:'',
      selectedSolution_index:'',
      ImageName:'',
      Prompt:'',
      Object_Similarity:[],
      Attribute_Similarity:[],
      data: [
        [0.1, 0.2, 0.3, 0.4, 0.5],
        [0.2, 0.3, 0.4, 0.5, 0.6],
        [0.3, 0.4, 0.5, 0.6, 0.7],
        [0.4, 0.5, 0.6, 0.7, 0.8],
        [0.5, 0.6, 0.7, 0.8, 0.9]
      ],
      data_transfor: [
        [0.1, 0.2, 0.3, 0.4, 0.5],
        [0.2, 0.3, 0.4, 0.5, 0.6],
        [0.3, 0.4, 0.5, 0.6, 0.7],
        [0.4, 0.5, 0.6, 0.7, 0.8],
        [0.5, 0.6, 0.7, 0.8, 0.9]
      ],
 
      margin: 65, 
      xLabels: ['1', '2', '3', '4', '5'],
      yLabels: ['1', '2', '3', '4', '5'],

      data2: [
        [0.1, 0.2, 0.3, 0.4, 0.5],
        [0.2, 0.3, 0.4, 0.5, 0.6],
        [0.3, 0.4, 0.5, 0.6, 0.7],
        [0.4, 0.5, 0.6, 0.7, 0.8],
        [0.5, 0.6, 0.7, 0.8, 0.9]
      ],
      data2_transfor: [
        [0.1, 0.2, 0.3, 0.4, 0.5],
        [0.2, 0.3, 0.4, 0.5, 0.6],
        [0.3, 0.4, 0.5, 0.6, 0.7],
        [0.4, 0.5, 0.6, 0.7, 0.8],
        [0.5, 0.6, 0.7, 0.8, 0.9]
      ],
      size: 360, 
      margin: 65, 
      xLabels2: ['1', '2', '3', '4', '5'],
      yLabels2: ['1', '2', '3', '4', '5'],
      rowIndex:'',
      rowIndex2:'',
      rowIndex3:'',
      tableData: [
        
      ],
      select_concept:'',
     
      imageData_norm: [],
      // imageData:[],
      enlargedImage: null,
      X:'',
      Y:'',
      G:'',
      clickCount: 0,
      submit_lock:0,
      metaphor:0,
      Object_Similarity_Base:[],
      Attribute_Similarity_Base:[],
      MaxMin:false,
      // imageData_first:[],
      imageData: [    
      ],

      imageData_first:[     
      ],
      enlargedImage: null

    };
  },
  computed: {
    attributeA() {
      if (this.selectedDataa) {
        const A=this.selectedDataa.attributes.split(',')
        this.selectedAttributeA=A[0]
        return this.selectedDataa.attributes.split(',');
      }
      return [];
    },
    attributeB() {
      if (this.selectedDatab) {
        const B=this.selectedDatab.attributes.split(',')
        this.selectedAttributeB=B[0]
        return this.selectedDatab.attributes.split(',');
      }
      return [];
    }
   
  },
  mounted() {
    window.vm = this;
    window.couttt = this.couttt;
    window.saveJsonData=this.saveJsonData;
    window.loadData=this.loadData;
    this.drawSankeyDiagram1();
    this.drawSankeyDiagram2();
    // this.renderChart();

    this.clickListener = event => {
      this.clickCount++; 
    };
    window.addEventListener('click', this.clickListener);

  },
  beforeDestroy() {
    window.removeEventListener('click', this.clickListener);
  },
  methods: {

    //将输入的图片数据进行归一化处理，并将结果存储在 this.imageData_norm 中
    normalizeImageData(imageData) {
  // 检查数组是否为空
  if (imageData.length === 0) {
  
    return []; // 返回一个空数组或其他适当的响应
  }

   
  if (imageData.length === 1) {
  
    this.imageData_norm=imageData
    return []; // 直接返回原数组
  }


  // 初始化最大值和最小值
  let minX = imageData[0].x, maxX = imageData[0].x;
  let minY = imageData[0].y, maxY = imageData[0].y;

  // 找到x和y的最大值和最小值
  imageData.forEach(item => {
    if (item.x < minX) minX = item.x;
    if (item.x > maxX) maxX = item.x;
    if (item.y < minY) minY = item.y;
    if (item.y > maxY) maxY = item.y;
  });

if(maxX==minX||maxY==minY) {
  
  this.imageData_norm=imageData
  return []; // 直接返回原数组
}


  // 归一化x和y的值
  const normalizedData = imageData.map(item => ({
   url:item.url,
  x: +((Number(item.x) - Number(minX)) / (Number(maxX) - Number(minX))).toFixed(3),
  y: +((item.y - minY) / (maxY - minY)).toFixed(3),
  index:item.index

  }));

  this.imageData_norm= normalizedData;
},

    toggleEditing(row) {
      this.message="Modifying entity..."
      if (this.activeTab=='tab1'){
        this.select_concept=this.conceptA;
      }
      if (this.activeTab=='tab2'){
         this.select_concept=this.conceptB;
      }

      if (row.editing) {
        this.$set(row, 'editing', false);
      if(this.imageData.length>0){
        this.MaxMin=true
      }
      this.isLoading=true
        get_object1_reason_att(row.entity,this.select_concept).then(response => {
          
          row.reason=response.data.object1[0][0]
          row.attributes=response.data.object1[0].slice(1).join(',')
          row.image=false
          this.Similarity_Object();
          this.message="Entity modification completed."
          this.isLoading=false 
        });

      } else {
        this.$set(row, 'editing', true);
      }
    },

    handleSelect(index, row) {
      this.selectedSolution_index=row[0]
      this.rowIndex3=index
    },

    drawSankeyDiagram1() {
      const self = this;
  // 计算桑基图的大小
  const sankeyWidth = this.size+350;
  const sankeyHeight = this.size - 50;
  const topMargin = 70; // 桑基图距离顶部的距离

  const svg = d3.select(this.$refs.svg);

  // 创建一个 SVG 元素并清空其中的内容
  svg.selectAll("*").remove();

  // 定义颜色比例尺
  // const colorScale = d3.scaleLinear()
  //     .domain([0,0.5, 1])
  //     .range(["#5e3c99", "#f1a340","#e66101"]);
  // const colorScale = d3.scaleLinear()
  //   .domain([0, 0.125, 0.25, 0.375, 0.5, 0.625, 0.75, 0.875,  1])
  //   .range(['#542788','#8073ac','#b2abd2','#d8daeb','#e9e3db','#fee0b6','#fdb863','#e08214','#b35806']);

  // const colorScale = d3.scaleLinear()
  //   .domain([0, 0.33, 0.67,  1])
  //   .range(['#998ec3','#d8daeb','#fee0b6','#f1a340']);

    const opacity_value=0.8
    const colorScale = d3.scaleLinear()
    .domain([0, 0.33, 0.67, 1])
    .range([
        d3.color('#998ec3').copy({ opacity: opacity_value }),  // 设置透明度
        d3.color('#d8daeb').copy({ opacity: opacity_value }),  // 设置透明度
        d3.color('#fee0b6').copy({ opacity: opacity_value }),  // 设置透明度
        d3.color('#f1a340').copy({ opacity: opacity_value })   // 设置透明度
    ]);




    const gradient2 = svg.append("defs")
            .append("linearGradient")
            .attr("id", "gradient2");

        gradient2.selectAll("stop")
            .data(colorScale.ticks().map((t, i, n) => ({
                offset: `${100 * t}%`,
                color: colorScale(t)
            })))
            .enter().append("stop")
            .attr("offset", d => d.offset)
            .attr("stop-color", d => d.color);

svg.append("rect")
  .attr("x", 1960) // 设置矩形的 x 位置
  .attr("y", 1115) // 设置矩形的 y 位置
  .attr("width", 350)
  .attr("height", 80)
  .style("fill", "url(#gradient2)")
  .attr("transform", "scale(0.3)"); // 设置缩放




   
 
  // 创建桑基图布局
  const sankeyLayout = d3Sankey.sankey()
    .nodeWidth(15)
    .nodePadding(10)
    .size([sankeyWidth, sankeyHeight - topMargin]); // 调整高度以考虑顶部距离

  // 设置桑基图的节点和链接数据
  const xNodes = this.xLabels.map((label, i) => ({ name: label, nodeType: "x", index: i }));
  const yNodes = this.yLabels.map((label, i) => ({ name: label, nodeType: "y", index: i }));
  const alpha = 0.5;  // 设定透明度
  const allNodes = xNodes.concat(yNodes);
  const links = [];
  this.data.forEach((row, i) => {
    row.forEach((value, j) => {
      links.push({
        source: i, // 修改这里的 source
        target: this.yLabels.length + j, // 修改这里的 target
        value: value,
        color: colorScale(this.data_transfor[i][j]),
        X:i,
        Y:j,
        
      });
    });
  });

  // 计算桑基图布局
  const { nodes: sankeyNodes, links: sankeyLinks } = sankeyLayout({ nodes: allNodes, links: links });


// 创建新的渐变
const gradient = svg.append("defs").selectAll("linearGradient")
    .data(sankeyLinks)
    .enter().append("linearGradient")
    .attr("id", (d, i) => "gradient-" + i) // 使用不同的渐变 ID
    .attr("gradientUnits", "userSpaceOnUse")
    .attr("x1", (d) => d.source.x1)
    .attr("x2", (d) => d.target.x0);

  gradient.append("stop")
    .attr("offset", "0%")
    .attr("stop-color", (d) => d.color);

  gradient.append("stop")
    .attr("offset", "100%")
    .attr("stop-color", (d) => d.color);

   
  // 绘制节点
  svg.append("g")
    .attr("transform", `translate(0, ${topMargin})`) // 调整高度以考虑顶部距离
    .selectAll("rect")
    .data(sankeyNodes)
    .enter().append("rect")
    .attr("x", (d) => d.x0)
    .attr("y", (d) => d.y0)
    .attr("height", (d) => d.y1 - d.y0)
    .attr("width", (d) => d.x1 - d.x0)
    // .style("fill", (d) => `url(#gradient-${d.index})`) // 使用渐变填充
    .style("fill", (d) =>{
    if(d.index<5){
    return colorScale(this.sentimentO1[d.index])
    }
    else{
      return colorScale(this.sentimentO2[d.index%5])
    }
  }
  ) // 使用渐变填充
    .style("stroke", "#fff");
  
  // 绘制链接
  svg.append("g")
    .attr("transform", `translate(0, ${topMargin})`) // 调整高度以考虑顶部距离
    .selectAll("path")
    .data(sankeyLinks)
    .enter().append("path")
    .attr("d", d3Sankey.sankeyLinkHorizontal())
    .attr("stroke", (d) => d.color)
    .attr("stroke-width", (d) => Math.max(1, d.width))
    .style("fill", "none")
    .on("mouseenter", function(event, d) {
        const originalColor = d3.hsl(d.color);
        const darkerColor = originalColor.darker(1); // 使颜色变深
        d3.select(this)
            .style("stroke", darkerColor.toString()); // 设置变深后的颜色
    })
    .on("mouseleave", function(event, d) {
        d3.select(this)
            .style("stroke-opacity", 1)
            .style("stroke", d.color); // 恢复原来的颜色
    })
    .on("click", function(event, d) {
        // 假设 Vue 实例绑定在 window.vueApp 上
       console.log(d.X,d.Y)
       self.selectEntitya_new(d.X)
       self.selectEntityb_new(d.Y)
    });


  // 添加节点标签
  svg.append("g")
    .attr("transform", `translate(0, ${topMargin})`) // 调整高度以考虑顶部距离
    .selectAll("text")
    .data(sankeyNodes)
    .enter().append("text")
    // .attr("x", (d) => d.x1 + 6) // 设置 x 坐标为节点的右侧
    .attr("x", (d) => {
    if (d.x0 < sankeyWidth / 2) {
      // 左边的节点
      return d.x0 + 16;
    } else {
      // 右边的节点
      return d.x1 - 16;
    }
  })
    .attr("y", (d) => (d.y0 + d.y1) / 2)
    .attr("dy", "0.35em")
    // .attr("text-anchor", "start") // 设置文本锚点为起始点
    .attr("text-anchor", (d) => {
    if (d.x0 < sankeyWidth / 2) {
      // 左边的节点
      return "start";
    } else {
      // 右边的节点
      return "end";
    }
  })
    .attr("font-size", "18px")
    .text((d) => d.name);

  // 添加标题
  svg.append("text")
    .attr("x", 300) 
    .attr("y", 60) 
    .attr("fill", "black") 
    .style("font-size", "18px") 
    .text("Objects Analysis");

    svg.append("text")
        .attr("x", 20) 
        .attr("y", 330) 
        .attr("fill", "black") 
        .style("font-size", "14px") 
        .text("Degree of Similarity: Little - Perfect");

        svg.append("text")
        .attr("x", 444) 
        .attr("y", 330) 
        .attr("fill", "black") 
        .style("font-size", "14px") 
        .text("Degree of Sentiment: Negative - Positive");

    // svg.append('image')
    //   .attr('xlink:href', this.url_1) 
    //   .attr('x', 1130) 
    //   .attr('y', 200) 
    //   .attr('transform', 'scale(0.3)'); 
    svg.append('image')
      .attr('xlink:href', this.url_11) 
      .attr('x', 80) 
      .attr('y', 1130) 
      .attr('transform', 'scale(0.3)'); 
    //  svg.append('image')
    //   .attr('xlink:href', this.url_12) 
    //   .attr('x', 2020) 
    //   .attr('y', 1115) 
    //   .attr('transform', 'scale(0.3)'); 
      
}
,

drawSankeyDiagram2() {
  const self=this
  // 计算桑基图的大小
  const sankeyWidth = this.size+350 ;
  const sankeyHeight = this.size - 50;
  const topMargin = 70; // 桑基图距离顶部的距离

  const svg = d3.select(this.$refs.svg2);

  // 创建一个 SVG 元素并清空其中的内容
  svg.selectAll("*").remove();
  svg.style("overflow", "visible");

  // 定义颜色比例尺
  // const colorScale = d3.scaleLinear()
  //     .domain([0,0.5, 1])
  //     .range(["#80cdc1", "#dfc27d", "#a6611a"]);
  // const colorScale = d3.scaleLinear()
  //   .domain([0, 0.125, 0.25, 0.375, 0.5, 0.625, 0.75, 0.875,  1])
  //   .range(['#01665e','#35978f','#80cdc1','#c7eae5', '#dae1e0', '#f6e8c3','#dfc27d','#bf812d','#8c510a']);
  // const colorScale = d3.scaleLinear()
  //   .domain([0, 0.33,0.67,  1])
  //   .range(['#5ab4ac', '#c7eae5','#f6e8c3', '#d8b365']);
    // const colorScale2 = d3.scaleLinear()
    // .domain([0, 0.33,0.67,  1])
    // .range(['#5ab4ac', '#c7eae5','#f6e8c3', '#d8b365']);


    const opacity_value=0.8
    const colorScale = d3.scaleLinear()
    .domain([0, 0.33, 0.67, 1])
    .range([
        d3.color('#5ab4ac').copy({ opacity: opacity_value }),  // 设置透明度
        d3.color('#c7eae5').copy({ opacity: opacity_value }),  // 设置透明度
        d3.color('#f6e8c3').copy({ opacity: opacity_value }),  // 设置透明度
        d3.color('#d8b365').copy({ opacity: opacity_value })   // 设置透明度
    ]);

    const colorScale2 = d3.scaleLinear()
    .domain([0, 0.33, 0.67, 1])
    .range([
        d3.color('#5ab4ac').copy({ opacity: opacity_value }),  // 设置透明度
        d3.color('#c7eae5').copy({ opacity: opacity_value }),  // 设置透明度
        d3.color('#f6e8c3').copy({ opacity: opacity_value }),  // 设置透明度
        d3.color('#d8b365').copy({ opacity: opacity_value })   // 设置透明度
    ]);





  
    const gradient3 = svg.append("defs")
            .append("linearGradient")
            .attr("id", "gradient3");

        gradient3.selectAll("stop")
            .data(colorScale2.ticks().map((t, i, n) => ({
                offset: `${100 * t}%`,
                color: colorScale2(t)
            })))
            .enter().append("stop")
            .attr("offset", d => d.offset)
            .attr("stop-color", d => d.color);

svg.append("rect")
  .attr("x", 1960) // 设置矩形的 x 位置
  .attr("y", 1115) // 设置矩形的 y 位置
  .attr("width", 350)
  .attr("height", 80)
  .style("fill", "url(#gradient3)")
  .attr("transform", "scale(0.3)"); // 设置缩放





    // ['#7f3b08','#b35806','#e08214','#fdb863','#fee0b6','#f7f7f7','#d8daeb','#b2abd2','#8073ac','#542788','#2d004b']

  // 创建桑基图布局
  const sankeyLayout = d3Sankey.sankey()
    .nodeWidth(15)
    .nodePadding(10)
    .size([sankeyWidth, sankeyHeight - topMargin]); // 调整高度以考虑顶部距离

  // 设置桑基图的节点和链接数据
  const xNodes = this.xLabels2.map((label, i) => ({ name: label, nodeType: "x", index: i }));
  const yNodes = this.yLabels2.map((label, i) => ({ name: label, nodeType: "y", index: i }));

  const allNodes = xNodes.concat(yNodes);
  const links = [];
  this.data2.forEach((row, i) => {
    row.forEach((value, j) => {
      links.push({
        source: i, // 修改这里的 source
        target: this.yLabels2.length + j, // 修改这里的 target
        value: value,
        color: colorScale(this.data2_transfor[i][j]),
        X:i,
        Y:j,
      });
    });
  });

  // 计算桑基图布局
  const { nodes: sankeyNodes, links: sankeyLinks } = sankeyLayout({ nodes: allNodes, links: links });


  // 创建新的渐变
  const gradient = svg.append("defs").selectAll("linearGradient")
    .data(sankeyLinks)
    .enter().append("linearGradient")
    .attr("id", (d, i) => "gradient2-" + i) // 使用不同的渐变 ID
    .attr("gradientUnits", "userSpaceOnUse")
    .attr("x1", (d) => d.source.x1)
    .attr("x2", (d) => d.target.x0);

  gradient.append("stop")
    .attr("offset", "0%")
    .attr("stop-color", (d) => d.color);

  gradient.append("stop")
    .attr("offset", "100%")
    .attr("stop-color", (d) => d.color);
  
  // 绘制节点
  svg.append("g")
    .attr("transform", `translate(0, ${topMargin})`) // 调整高度以考虑顶部距离
    .selectAll("rect")
    .data(sankeyNodes)
    .enter().append("rect")
    .attr("x", (d) => d.x0)
    .attr("y", (d) => d.y0)
    .attr("height", (d) => d.y1 - d.y0)
    .attr("width", (d) => d.x1 - d.x0)
    // .style("fill", (d) => `url(#gradient2-${d.index})`) 
    .style("fill", (d) =>{
    if(d.index<5){
    return colorScale(this.sentimentA1[d.index])
    }
    else{
      return colorScale(this.sentimentA2[d.index%5])
    }
  })
    .style("stroke", "#fff");


  // 绘制链接
  svg.append("g")
    .attr("transform", `translate(0, ${topMargin})`) // 调整高度以考虑顶部距离
    .selectAll("path")
    .data(sankeyLinks)
    .enter().append("path")
    .attr("d", d3Sankey.sankeyLinkHorizontal())
    .attr("stroke", (d) => d.color)
    .attr("stroke-width", (d) => Math.max(1, d.width))
    .style("fill", "none")
    .on("mouseenter", function(event, d) {
        const originalColor = d3.hsl(d.color);
        const darkerColor = originalColor.darker(1); // 使颜色变深
        d3.select(this)
            .style("stroke", darkerColor.toString()); // 设置变深后的颜色
    })
    .on("mouseleave", function(event, d) {
        d3.select(this)
            .style("stroke-opacity", 1)
            .style("stroke", d.color); // 恢复原来的颜色
    })
    .on("click", function(event, d) {
        // 假设 Vue 实例绑定在 window.vueApp 上
       console.log(d.X,d.Y)
       self.selectAttribute_new(d.X,d.Y)
    });






    svg.append("g")
    .attr("transform", `translate(0, ${topMargin})`)
    .selectAll("text")
    .data(sankeyNodes)
    .enter().append("text")
    // .attr("x", (d) => d.x1 + 6) // 设置 x 坐标为节点的右侧
    .attr("x", (d) => {
    if (d.x0 < sankeyWidth / 2) {
      // 左边的节点
      return d.x0 + 16;
    } else {
      // 右边的节点
      return d.x1 - 16;
    }
  })
    .attr("y", (d) => (d.y0 + d.y1) / 2)
    .attr("dy", "0.35em")
    // .attr("text-anchor", "start") // 设置文本锚点为起始点
    .attr("text-anchor", (d) => {
    if (d.x0 < sankeyWidth / 2) {
      // 左边的节点
      return "start";
    } else {
      // 右边的节点
      return "end";
    }
  })
    .attr("font-size", "18px")
    .text((d) => d.name);
    
    svg.append("text")
        .attr("x", 300) 
        .attr("y", 60) 
        .attr("fill", "black") 
        .style("font-size", "18px") 
        .text("Attributes Analysis");

        svg.append("text")
        .attr("x", 20) 
        .attr("y", 330) 
        .attr("fill", "black") 
        .style("font-size", "14px") 
        .text("Degree of Similarity: Little - Perfect");

        svg.append("text")
        .attr("x", 444) 
        .attr("y", 330) 
        .attr("fill", "black") 
        .style("font-size", "14px") 
        .text("Degree of Sentiment: Negative - Positive");



    // svg.append('image')
    //   .attr('xlink:href', this.url_2) 
    //   .attr('x', 1130) 
    //   .attr('y', 200) 
    //   .attr('transform', 'scale(0.3)'); 

      // svg.append('image')
      // .attr('xlink:href', this.url_2) 
      // .attr('x', 330) 
      // .attr('y', 1040) 
      // .attr('transform', 'scale(0.3)'); 
      svg.append('image')
      .attr('xlink:href', this.url_21) 
      .attr('x', 80) 
      .attr('y', 1130) 
      .attr('transform', 'scale(0.3)'); 
    //  svg.append('image')
    //   .attr('xlink:href', this.url_22) 
    //   .attr('x', 2020) 
    //   .attr('y', 1115) 
    //   .attr('transform', 'scale(0.3)'); 
},

    Similarity_Object(){
      const A=this.conceptATableData.map(item => item.entity)
      const B=this.conceptBTableData.map(item => item.entity)
      //将每个实体的单词提取前三个字符，然后用下划线连接起来
      // const AfirstWords = A.map(item => {
      //   return item.split(" ").map(word => word.substring(0, 3)).join("_");
      // });

      // const BfirstWords = B.map(item => {
      //   return item.split(" ").map(word => word.substring(0, 3)).join("_");
      // });

      this.xLabels=A
      this.yLabels=B

      const entityArrayA = JSON.stringify(A);
      const entityArrayB = JSON.stringify(B);

      get_clip_similarity(entityArrayA,entityArrayB).then(response => {
        this.Object_Similarity=response.data.similarity_matrix
        this.data=response.data.similarity_matrix
        this.Object_Similarity_Base=response.data.base_data
        get_transfor(entityArrayA,entityArrayB).then(response => {
          this.data_transfor=response.data.result
          this.sentimentO1=response.data.result_data1
          this.sentimentO2=response.data.result_data2
          this.objectflag=false
          this.drawSankeyDiagram1()
          this.objectflag=true
        })
      })
    },

    Similarity_Attribute(){
      if(this.selectedEntityA==''||this.selectedEntityB==''){
        this.message="Please select two entities."
        this.popupContent=this.message
        this.showPopup()
        return
      }
      this.message="Calculating attribute similarity..."
      this.isLoading = true;
       const entityArrayA = JSON.stringify(this.attributeA);
       const entityArrayB = JSON.stringify(this.attributeB);

    
      const AfirstWords = this.attributeA.map(item => {
 
  return item.split(" ").map(word => word.substring(0, 3)).join("_");
});

      
      
        const BfirstWords = this.attributeB.map(item => {
  
  return item.split(" ").map(word => word.substring(0, 3)).join("_");
});

        this.xLabels2=this.attributeA.map(item => {
 
 return item;
});
       this.yLabels2=this.attributeB.map(item => {
  
  return item;
});

    

       get_clip_similarity(entityArrayA,entityArrayB).then(response => {

        this.Attribute_Similarity=response.data.similarity_matrix
        this.data2=response.data.similarity_matrix
        this.Attribute_Similarity_Base=response.data.base_data
    
        this.message="Attribute similarity generated."
        
        get_transfor(entityArrayA,entityArrayB).then(response => {
   this.data2_transfor=response.data.result
   this.sentimentA1=response.data.result_data1
   this.sentimentA2=response.data.result_data2
   this.drawSankeyDiagram2()
   this.isLoading = false;
 })
 
      })

    },

    Dalle_Start(){
      if(this.Attribute_Similarity=='')
      {
        this.message="Please calculate attribute similarity first."
        this.popupContent=this.message
        this.showPopup()
        return
      }
      if(this.rowIndex3 === null || this.rowIndex3 === '')
      {
        this.message="Please select a plan first."
        this.popupContent=this.message
        this.showPopup()
        return
      }

      this.message="Generating image..."
      this.isLoading=true
      this.selectedAttributeA_index= this.attributeA.indexOf(this.selectedAttributeA)
       this.selectedAttributeB_index= this.attributeB.indexOf(this.selectedAttributeB)
     
      const X_img=this.Object_Similarity_Base[this.selectedEntityA_index][this.selectedEntityB_index]
      const Y_img=this.Attribute_Similarity_Base[this.selectedAttributeA_index][this.selectedAttributeB_index]

      const X_img_first=this.Object_Similarity[this.selectedEntityA_index][this.selectedEntityB_index]
      const Y_img_first=this.Attribute_Similarity[this.selectedAttributeA_index][this.selectedAttributeB_index]


      this.ImageName=new Date().getTime()+this.conceptA+'_'+this.selectedEntityA+'_'+this.selectedAttributeA+'_'+this.conceptB+'_'+this.selectedEntityB+'_'+this.selectedAttributeB+'_'+X_img+'_'+Y_img+'.png'
    
      this.Prompt=`Generate an image that creatively blends ${this.selectedEntityA} with ${this.selectedEntityB}, they should be blend into a single object that has elements from both.`+
                  `Highlight the results of blending (${this.selectedAttributeA}) of ${this.selectedEntityA} with (${this.selectedAttributeB}) of ${this.selectedEntityB} in the resulting blended image.`+ 
                  this.selectedSolution_index  +
                 ` The blended image symbolizes the meaning of (${this.metaphor}).The image should have a plain,solid-color background and no text or words.`


      const url_img=this.url_image_base+this.ImageName




       

 
    
   

      get_object_common2(this.Prompt,this.ImageName,this.img_mode).then(response => {
        const newImage= { url: url_img, x: X_img, y: Y_img,index:1 }

        const first= { url: url_img, x: X_img_first, y: Y_img_first, index:1}


       
        let foundMatchingData = false;

        // 从后往前遍历数组
        for (let i = this.imageData.length - 1; i >= 0; i--) {
          const data = this.imageData[i];

          // 检查是否存在x和y值与新生成图片数据的x和y值相同的数据
          if (data.x === newImage.x && data.y === newImage.y) {
            // 找到匹配的数据，设置新生成图片数据的index为匹配数据的index加1
            newImage.index = data.index + 1;
            first.index = data.index + 1;
            
            foundMatchingData = true;
            break; // 结束遍历
          }
        }

        // 如果没有找到匹配的数据，则设置新生成图片数据的index为1
        if (!foundMatchingData) {
          newImage.index = 1;
          first.index=1;
        }

        // 将修改后的新生成图片数据添加到数组中
        this.imageData.push(newImage)

        this.imageData_first.push(first)

        if (this.svgCreated){
          this.renderChart();
          this.svgCreated=false;
        }
    
      this.addImage()
   
        this.message="Image generation complete"
        this.isLoading=false
      }).catch(error => {
    // 处理错误响应
    if (error.response.status === 500) {
      // 显示错误提示给用户
      this.message="Wrong!Please click again..."
      this.popupContent=this.message
      this.showPopup()
      this.isLoading=false
    } else {
      // 处理其他类型的错误
      this.message="Wrong!Please click again..."
      this.popupContent=this.message
      this.showPopup()
      this.isLoading=false
    }
  });

    },

    Dalle_Start2(name,row){
      this.message="Generating preview image."
      this.isLoading=true
      this.ImageName=name+'.png'
      this.Prompt=`Imagine a photo about ${name}` 


      get_object_common2(this.Prompt,this.ImageName,this.img_mode).then(response => {
        // var url_img=this.url_image_base+'phone.png'
        var url_img=this.url_image_base+  this.ImageName

        row.image= url_img
        this.message="Preview image generated."
        this.isLoading=false
              
      }).catch(error => {
    // 处理错误响应
    if (error.response.status === 500) {
      // 显示错误提示给用户
      this.message="Wrong!Please click again..."
      this.popupContent=this.message
      this.showPopup()
      this.isLoading=false
     
    } else {
      // 处理其他类型的错误
      this.message="Wrong!Please click again..."
      this.popupContent=this.message
      this.showPopup()
      this.isLoading=false
    }
  });
    },

    solusion(){
      if (this.selectedEntityB==''||this.selectedEntityA=='') {
      // 显示错误提示给用户
      this.message="Please select two entities."
      this.popupContent=this.message
      this.showPopup()
    }
    else{
      this.message="Generating integration plan."
      this.isLoading=true
      this.tableData=[]
      this.rowIndex3=''
      get_object_common(this.selectedEntityA,this.selectedAttributeA,this.selectedEntityB,this.selectedAttributeB).then(response => {
       
          this.selectedSolusion=response.data.object_solusion
          this.tableData=response.data.object_solusion_all

          this.message="Integration plan generated."
          this.isLoading=false

      })
    }
      
    },
    submit() {
      if(this.conceptA=='' || this.conceptB==''){
        this.message="Please select two concepts."
        this.popupContent=this.message
        this.showPopup()
      }
      else{  
        if (this.imageData.length > 0) {
          this.MaxMin=true
        }
      this.message="Conducting inference..."
      this.isLoading = true;
      this.rowIndex=''
      this.rowIndex2=''
      this.rowIndex3=''
      this.conceptATableData=[],
      this.conceptBTableData=[],
      this.tableData=[]
      this.$forceUpdate(); // 在更新数据后，手动触发组件更新
      get_object1_and_object2(this.conceptA,this.conceptB).then(response => {
          this.submit_lock=0
       
          this.object_reason1=response.data.object1
          this.object_reason2=response.data.object2

          this.object_att1=response.data.object1_att
          this.object_att2=response.data.object2_att
const defaultData = { entity: 'null', image: false, reason: 'null', attributes: 'null' };

for (let i = 0; i < 5; i++) {
 
  const hasReasonData = i < this.object_reason1.length && this.object_reason1[i] != null;
  const hasAttData = i < this.object_att1.length && this.object_att1[i] != null;

 
  const newData = {
    entity: hasReasonData ? this.object_reason1[i][0] : defaultData.entity,
    image: false, 
    reason: hasReasonData ? this.object_reason1[i][1] : defaultData.reason,
    attributes: hasAttData ? this.object_att1[i].join(',') : defaultData.attributes,
  };

  
  this.conceptATableData.push(newData);
}
 

for (let i = 0; i < 5; i++) {

  const hasReasonData = i < this.object_reason2.length && this.object_reason2[i] != null;
  const hasAttData = i < this.object_att2.length && this.object_att2[i] != null;

  
  const newData = {
    entity: hasReasonData ? this.object_reason2[i][0] : defaultData.entity,
    image: false, 
    reason: hasReasonData ? this.object_reason2[i][1] : defaultData.reason,
    attributes: hasAttData ? this.object_att2[i].join(',') : defaultData.attributes,
  };

  
  this.conceptBTableData.push(newData);
}
      this.Similarity_Object();
      this.message="Inference completed."
      this.isLoading = false;    

        })

      }


      
    },
    analyze_sentence() {
      if(this.inputText==''){
        this.message="Please enter a sentence."
        this.popupContent=this.message
        this.showPopup()
        return
      }
      this.message="Analyzing the sentence."
      this.isLoading = true;
      get_spacy22(this.inputText).then(response => {
        this.concepts=response.data.Concepts
        this.message="Analysis complete"
        this.metaphor=response.data.Metaphor
        this.isLoading = false;
      })
      

    },
    toggleTable(index) {
      this.$set(this.showFullTable, index, !this.showFullTable[index]);
      this.$nextTick(() => {
        this.$refs[`table${index + 1}`].doLayout(); 
      });
    },
    selectAttribute_new(x,y){
      if(this.attributeA.length === 0 || this.attributeB.length === 0){
        console.log("false")
        return;
      }
      console.log("true")
      console.log(this.attributeA)
      this.selectedAttributeA=this.attributeA[x]
      this.selectedAttributeB=this.attributeB[y]
    },

    selectEntitya_new(index) {
      if (!this.objectflag) {
        console.log("false")
    // 如果 objectflag 为false，则跳过这个函数
    return;
  }
  console.log("true")
      this.Attribute_Similarity=[]
      this.rowIndex=index
      this.selectedEntityA_index=index
      this.selectedDataa = this.conceptATableData[index];
      this.selectedEntityA = this.selectedDataa.entity;

    },

    selectEntityb_new(index) {
      if (!this.objectflag) {
        console.log("false")
    // 如果 objectflag 为false，则跳过这个函数
    return;
  }
  console.log("true")
      this.Attribute_Similarity=[]
      this.rowIndex2=index
      this.selectedEntityB_index=index
      this.selectedDatab = this.conceptBTableData[index];
      this.selectedEntityB = this.selectedDatab.entity;
    },




    selectEntitya(entity,index) {
      this.Attribute_Similarity=[]
      this.rowIndex=index
      this.selectedEntityA_index=index
      this.selectedDataa = entity;
      this.selectedEntityA = this.selectedDataa.entity;

    },
    selectEntityb(entity,index) {
      this.Attribute_Similarity=[]
      this.rowIndex2=index
      this.selectedEntityB_index=index
      this.selectedDatab = entity;
      this.selectedEntityB = this.selectedDatab.entity;
    },
    startdraw() {
    },

  tableRowClassName({ row,rowIndex }) {
      return rowIndex === this.rowIndex ? 'row-selected' : '';
    },
    tableRowClassName2({ row,rowIndex }) {
      return rowIndex === this.rowIndex2 ? 'row-selected' : '';
    },
    tableRowClassName3({ row,rowIndex }) {
      return rowIndex === this.rowIndex3 ? 'row-selected' : '';
    },

    renderChart() {
      d3.select(this.$refs.container).html("");
      const { width, height } = { width: 1453, height: 850 }
      const margin = { top: 80, right: 80, bottom: 90, left: 100 }
      const innerWidth = width - margin.left - margin.right
      const innerHeight = height - margin.top - margin.bottom

      const svg = d3.select(this.$refs.container).append('svg')
          .attr('width', width)
          .attr('height', height)
          
          

      const g = svg.append('g')
          .attr('transform', `translate(${margin.left},${margin.top})`)
      this.G=g

      const xScale = d3.scaleLinear()
          .domain([0, 1])
          .range([0, innerWidth])

      const yScale = d3.scaleLinear()
          .domain([0, 1])
          .range([innerHeight, 0])

          this.X=xScale
          this.Y=yScale

      // 绘制网格线
      const xAxisGrid = d3.axisBottom(xScale).tickSize(-innerHeight).tickFormat('').ticks(10)
      const yAxisGrid = d3.axisLeft(yScale).tickSize(-innerWidth).tickFormat('').ticks(10)

      g.append('g')
          .attr('class', 'x grid')
          .attr('transform', `translate(0,${innerHeight})`)
          .call(xAxisGrid)
          .selectAll("line")
  .style("stroke", "lightgray"); // 只改变网格线颜色


      g.append('g')
          .attr('class', 'y grid')
          .call(yAxisGrid)
          .selectAll("line")
  .style("stroke", "lightgray"); // 只改变网格线颜色


      // Define the zoom behavior
      const zoomBehavior = d3.zoom()
          .scaleExtent([1, 10])
          .translateExtent([[0, 0], [width, height]]) // 限制平移范围
          .on('zoom', (event) => {
              // Update scales
              const new_xScale = event.transform.rescaleX(xScale)
              const new_yScale = event.transform.rescaleY(yScale)
              this.X=new_xScale
              this.Y=new_yScale

              // Update grid lines
              g.select('.x.grid').call(xAxisGrid.scale(new_xScale)) .selectAll("line")
  .style("stroke", "lightgray"); // 只改变网格线颜色
              g.select('.y.grid').call(yAxisGrid.scale(new_yScale)) .selectAll("line")
  .style("stroke", "lightgray"); // 只改变网格线颜色

              // Update image position and size
              g.selectAll('image')
                  .attr('x', d => new_xScale(d.x) - 70) // Example positioning
                  .attr('y', d => new_yScale(d.y) - 70)
                  .attr('width', 140) // Adjust size based on zoom
                  .attr('height', 140)



                g.selectAll('.index-button2')
                .attr('cx', d => new_xScale(d.x) + 55)
                .attr('cy', d => new_yScale(d.y) - 55)

                g.selectAll('.index-label')
                .attr('x', d => new_xScale(d.x) + 60)
                .attr('y', d => new_yScale(d.y) - 44)

             

               


              // Update axes
              xAxis.call(d3.axisBottom(new_xScale))
              yAxis.call(d3.axisLeft(new_yScale))
              g.selectAll(".tick text") // 选择刻度标签
              .style("font-size", "14px"); // 修改字体大小
          })

      svg.call(zoomBehavior)

      
      const xAxis = g.append('g')
          .attr('transform', `translate(0,${innerHeight})`)
          .call(d3.axisBottom(xScale))

         

          const xAxisText = xAxis.append('text')
 
 .attr('fill', '#000')
 .attr('text-anchor', 'end')
 .attr('x', width-170)
 .attr('y', 40)
 .style('font-size', '18px') 
 .text('Object Similarity');

      const yAxis = g.append('g')
          .call(d3.axisLeft(yScale))

          g.selectAll(".tick text") // 选择刻度标签
          .style("font-size", "14px"); // 修改字体大小

        // 添加 Y 轴文本到单独的 <g> 元素中
const yAxisText = yAxis.append('text')
    .attr('fill', '#000')
    .attr('text-anchor', 'end')
    .attr('transform', 'rotate(-90)')
    .attr('y', -50)
    .attr('dy', '.71em')
    .style('font-size', '18px') 
    .text('Attribute Similarity');

this.addImage()
    },

    enlargeImage(data) {
      const imageSize = 512;
      const imageUrl = data.srcElement.href.animVal;

      // 创建放大预览图窗口
    const windowWidth = imageSize + 10; // 加上边框和内边距的宽度
    const windowHeight = imageSize + 10; // 加上边框、内边距和底部按钮的高度
    const windowX = (window.innerWidth - windowWidth) / 2;
    const windowY = (window.innerHeight - windowHeight) / 2;

    const imageWindow = d3.select('body')
        .append('div')
        .attr('class', 'image-window')
        .style('position', 'absolute')
        .style('width', `${windowWidth}px`)
        .style('height', `${windowHeight}px`)
        .style('left', `${windowX}px`)
        .style('top', `${windowY}px`)
        .style('border', '5px solid lightgray')
        .style('background-color', 'white');

    // 添加关闭窗口按钮
    imageWindow.append('button')
        .text('╳')
        .attr('class', 'close-button')
        .style('position', 'absolute')
        .style('background-color', '#c0392b')
        .style('color', 'white')
        .style('top', '0px')
        .style('right', '0px')
        .on('click', () => this.cancelEnlargement());

      // 创建放大预览图元素
      imageWindow.append('img')
        .attr('src', imageUrl)
        .attr('width', imageSize)
        .attr('height', imageSize);
    },

    cancelEnlargement() {
      d3.select('.image-window').remove(); // 移除放大预览图窗口
    },

    addImage(){
// Update existing chart with new image
const g = this.G

const xScale = this.X

const yScale = this.Y

if(this.MaxMin){
        this.normalizeImageData(this.imageData)}
        else{
          this.imageData_norm=this.imageData_first

       
        }
       
        this.G.selectAll('image').remove()
       // 清空所有之前的标签
this.G.selectAll('.index-label').remove();
this.G.selectAll('.index-button2').remove();


this.imageData_norm.forEach((img, index) => {
      
      this.G.append('image')
          .attr('href', img.url)
          .attr('x', this.X(img.x) - 70)
          .attr('y', this.Y(img.y) - 70)
          .attr('width', 140)
          .attr('height', 140)
          .attr('url', img.url)
          .datum(img) // Bind data to each image for easy access during zoom
          .on('click', d => {
if (img.index == 1) {
  console.log("enlargeImage")
this.enlargeImage(d);
} else {
console.log("enlargeImageGroup")
this.enlargeImageGroup(d);
console.log( this.imageData_norm)
}
})
  })

// 初始化一个对象来记录每个位置的最新标签
let latestLabels = {};

// 首先，遍历所有数据点，更新最新标签的记录
this.imageData_norm.forEach((img) => {
  let positionKey = `${img.x}-${img.y}`;
  latestLabels[positionKey] = img; // 假设img包含所有需要的信息
});

// 然后，遍历最新标签的记录，为每个唯一位置添加标签
Object.values(latestLabels).forEach((img) => {
  if(img.index>1){
 // 添加圆形按钮
 this.G.append('circle')
        .attr('class', 'index-button2')
        .attr('cx', this.X(img.x) + 55) // 圆心x坐标
        .attr('cy', this.Y(img.y) - 55) // 圆心y坐标
        .attr('r', 10) // 圆形按钮半径
        .style('fill', '#2c3e50') // 底色
        .style('stroke', 'white') // 边框颜色
        .style('stroke-width', 1) // 边框宽度
        .style('cursor', 'pointer')
        .style('pointer-events', 'none') // 防止按钮挡住点击事件
        .datum(img); // Bind data to each image for easy access during zoom


  this.G.append('text')
    .attr('class', 'index-label') // 使用一个通用类名
    .attr('x', this.X(img.x) + 60) // 根据图片的宽度调整位置，使文本位于图片右上方
    .attr('y', this.Y(img.y) - 44)
    .attr('text-anchor', 'end') // 确保文本右对齐，位于图片的右上角
    .attr('dy', '-5') // 轻微调整文本的垂直位置
    .text(img.index) // 显示img对象的index属性
    .attr('font-size', '18px') // 设置字体大小
    .attr('fill', 'white') // 设置文本颜色
    .datum(img); // Bind data to each image for easy access during zoom
  }
});

const images = this.G.selectAll('image')


    },

   

    enlargeImageGroup(data) {
  const imageSize = 512; // 图片尺寸
  const overlapImages = [];// 用于存储重叠的图片数据
  const firstimage = { url: null, x: 0.7, y: 0.8, index:1};

  for (let i = this.imageData_norm.length - 1; i >= 0; i--) {
    const img = this.imageData_norm[i];
    if (img.url === data.srcElement.href.animVal) {
      firstimage.url = img.url 
      firstimage.x = img.x
      firstimage.y = img.y
      firstimage.index = img.index;
      break;
    }
  }


  
  // 从后往前遍历 imageData 数组，找出与当前被选中图片的 x 值和 y 值都相等的图片
  for (let i = this.imageData_norm.length - 1; i >= 0; i--) {

   
    const img = this.imageData_norm[i];
    // 检查是否与当前图片数据重复
    const isDuplicate = overlapImages.some(existingImg => existingImg.url === img.url);

  
    if (img.x === firstimage.x && img.y === firstimage.y && !isDuplicate) {
      overlapImages.push(img); // 将重叠的图片数据添加到 overlapImages 数组中
     
     
    }
  }




  // 计算对话框的宽度
  const windowWidth = imageSize + 20; // 对话框宽度

  // 创建放大预览图窗口
  const windowHeight = imageSize + 20; // 对话框高度
  const windowX = (window.innerWidth - windowWidth) / 2;
  const windowY = (window.innerHeight - windowHeight) / 2;

  const imageWindow = d3.select('body')
    .append('div')
    .attr('class', 'image-window')
    .style('position', 'absolute')
    .style('width', `${windowWidth}px`)
    .style('height', `${windowHeight}px`)
    .style('left', `${windowX}px`)
    .style('top', `${windowY}px`)
    .style('border', '5px solid lightgray')
    .style('background-color', 'white')
    .style('overflow-x', 'hidden') // 水平滚动条
    .style('overflow-y', 'scroll'); // 禁用垂直滚动条

  // 添加关闭窗口按钮
  imageWindow.append('button')
    .text('╳')
    .attr('class', 'close-button')
    .style('position', 'absolute')
    .style('background-color', '#c0392b')
    .style('color', 'white')
    .style('top', '0px')
    .style('right', '0px')
    .on('click', () => this.cancelEnlargement());

  // 添加图片到对话框中
  overlapImages.forEach((imgData, index) => {
    imageWindow.append('img')
      .attr('src', imgData.url) // 设置正确的图片路径
      .attr('width', imageSize)
      .attr('height', imageSize)
      .style('margin-right', '10px'); // 添加图片间距
  });

  // 添加关闭窗口按钮
  imageWindow.append('button')
    .text('╳')
    .attr('class', 'close-button')
    .style('position', 'absolute')
    .style('background-color', '#c0392b')
    .style('color', 'white')
    .style('top', '0px')
    .style('right', '0px')
    .on('click', () => imageWindow.remove()); // 点击关闭按钮移除对话框
},

showPopup() {
      this.popupVisible = true;
    },
closePopup() {
      this.popupVisible = false;
    },

    zoomed(event) {
      const { transform } = event
      d3.select(this.$refs.container).selectAll('g')
        .attr('transform', transform)

      // 更新 index-button 的位置
      this.imageData_norm.forEach(img => {
        const x = transform.applyX(img.x);
        const y = transform.applyY(img.y);
        d3.select('.index-button-' + img.index)
          .attr('x', x + 40) // 设置按钮在图片内部右上角
          .attr('y', y - 60); // 设置按钮在图片内部右上角
      });
    },

    Couttt(){
      console.log("aaaaaaa")
    },
    saveJsonData() {
  const data = {
    objectflag: this.objectflag,
    sentimentO1: this.sentimentO1,
    sentimentO2: this.sentimentO2,
    sentimentA1: this.sentimentA1,
    sentimentA2: this.sentimentA2,
    svgCreated: this.svgCreated,
    isLoading: this.isLoading,
    popupVisible: this.popupVisible,
    popupContent: this.popupContent,
    img_mode: this.img_mode,
    img_option: this.img_option,
    concept_net_use: this.concept_net_use,
    url_1: this.url_1,
    url_2: this.url_2,
    url_11: this.url_11,
    url_12: this.url_12,
    url_21: this.url_21,
    url_22: this.url_22,
    message: this.message,
    selectedEntityA_index: this.selectedEntityA_index,
    selectedEntityB_index: this.selectedEntityB_index,
    selectedAttributeA_index: this.selectedAttributeA_index,
    selectedAttributeB_index: this.selectedAttributeB_index,
    url_image_base: this.url_image_base,
    inputText: this.inputText,
    concepts: this.concepts,
    conceptA: this.conceptA,
    conceptB: this.conceptB,
    conceptATableData: this.conceptATableData,
    conceptBTableData: this.conceptBTableData,
    activeTab: this.activeTab,
    selectedEntityA: this.selectedEntityA,
    selectedDataa: this.selectedDataa,
    selectedEntityB: this.selectedEntityB,
    selectedDatab: this.selectedDatab,
    selectedIndex: this.selectedIndex,
    showFullTable: this.showFullTable,
    selectedAttributeA: this.selectedAttributeA,
    selectedAttributeB: this.selectedAttributeB,
    object_reason1: this.object_reason1,
    object_reason2: this.object_reason2,
    object_att1: this.object_att1,
    object_att2: this.object_att2,
    selectedSolusion: this.selectedSolusion,
    selectedSolution_index: this.selectedSolution_index,
    ImageName: this.ImageName,
    Prompt: this.Prompt,
    Object_Similarity: this.Object_Similarity,
    Attribute_Similarity: this.Attribute_Similarity,
    data: this.data,
    data_transfor: this.data_transfor,
    margin: this.margin,
    xLabels: this.xLabels,
    yLabels: this.yLabels,
    data2: this.data2,
    data2_transfor: this.data2_transfor,
    size: this.size,
    xLabels2: this.xLabels2,
    yLabels2: this.yLabels2,
    rowIndex: this.rowIndex,
    rowIndex2: this.rowIndex2,
    rowIndex3: this.rowIndex3,
    tableData: this.tableData,
    select_concept: this.select_concept,
    imageData_norm: this.imageData_norm,
    enlargedImage: this.enlargedImage,
    X: this.X,
    Y: this.Y,
    G: this.G,
    clickCount: this.clickCount,
    submit_lock: this.submit_lock,
    metaphor: this.metaphor,
    Object_Similarity_Base: this.Object_Similarity_Base,
    Attribute_Similarity_Base: this.Attribute_Similarity_Base,
    MaxMin: this.MaxMin,
    imageData: this.imageData,
    imageData_first: this.imageData_first,
  };

  // const jsonData = JSON.stringify(data);

  // // 保存 JSON 数据到本地存储
  // localStorage.setItem('myData', jsonData);

  // console.log('Data saved to localStorage:');
  const jsonData = JSON.stringify(data);
const blob = new Blob([jsonData], { type: 'application/json' });
const url = URL.createObjectURL(blob);
const a = document.createElement('a');
a.href = url;
a.download = 'data.json';
document.body.appendChild(a);
a.click();
document.body.removeChild(a);
URL.revokeObjectURL(url);

console.log('Data saved as data.json');
},
async loadData() {
      try {
        const response = await fetch('/data - 2024-09-09T152743.454.json'); // 更新为你的 JSON 文件路径
        const data = await response.json();
        this.objectflag = data.objectflag;
        this.sentimentO1 = data.sentimentO1;
        this.sentimentO2 = data.sentimentO2;
        this.sentimentA1 = data.sentimentA1;
        this.sentimentA2 = data.sentimentA2;
        this.svgCreated = data.svgCreated;
        this.isLoading = data.isLoading;
        this.popupVisible = data.popupVisible;
        this.popupContent = data.popupContent;
        this.img_mode = data.img_mode;
        this.img_option = data.img_option;
        this.concept_net_use = data.concept_net_use;
        this.url_1 = data.url_1;
        this.url_2 = data.url_2;
        this.url_11 = data.url_11;
        this.url_12 = data.url_12;
        this.url_21 = data.url_21;
        this.url_22 = data.url_22;
        this.message = data.message;
        this.selectedEntityA_index = data.selectedEntityA_index;
        this.selectedEntityB_index = data.selectedEntityB_index;
        this.selectedAttributeA_index = data.selectedAttributeA_index;
        this.selectedAttributeB_index = data.selectedAttributeB_index;
        this.url_image_base = data.url_image_base;
        this.inputText = data.inputText;
        this.concepts = data.concepts;
        this.conceptA = data.conceptA;
        this.conceptB = data.conceptB;
        this.conceptATableData = data.conceptATableData;
        this.conceptBTableData = data.conceptBTableData;
        this.activeTab = data.activeTab;
        this.selectedEntityA = data.selectedEntityA;
        this.selectedDataa = data.selectedDataa;
        this.selectedEntityB = data.selectedEntityB;
        this.selectedDatab = data.selectedDatab;
        this.selectedIndex = data.selectedIndex;
        this.showFullTable = data.showFullTable;
        this.selectedAttributeA = data.selectedAttributeA;
        this.selectedAttributeB = data.selectedAttributeB;
        this.object_reason1 = data.object_reason1;
        this.object_reason2 = data.object_reason2;
        this.object_att1 = data.object_att1;
        this.object_att2 = data.object_att2;
        this.selectedSolusion = data.selectedSolusion;
        this.selectedSolution_index = data.selectedSolution_index;
        this.ImageName = data.ImageName;
        this.Prompt = data.Prompt;
        this.Object_Similarity = data.Object_Similarity;
        this.Attribute_Similarity = data.Attribute_Similarity;
        this.data = data.data;
        this.data_transfor = data.data_transfor;
        this.margin = data.margin;
        this.xLabels = data.xLabels;
        this.yLabels = data.yLabels;
        this.data2 = data.data2;
        this.data2_transfor = data.data2_transfor;
        this.size = data.size;
        this.xLabels2 = data.xLabels2;
        this.yLabels2 = data.yLabels2;
        this.rowIndex = data.rowIndex;
        this.rowIndex2 = data.rowIndex2;
        this.rowIndex3 = data.rowIndex3;
        this.tableData = data.tableData;
        this.select_concept = data.select_concept;
        this.imageData_norm = data.imageData_norm;
        this.enlargedImage = data.enlargedImage;
        this.X = data.X;
        this.Y = data.Y;
        this.G = data.G;
        this.clickCount = data.clickCount;
        this.submit_lock = data.submit_lock;
        this.metaphor = data.metaphor;
        this.Object_Similarity_Base = data.Object_Similarity_Base;
        this.Attribute_Similarity_Base = data.Attribute_Similarity_Base;
        this.MaxMin = data.MaxMin;
        this.imageData = data.imageData;
        this.imageData_first = data.imageData_first;
      } catch (error) {
        console.error('Error loading JSON data:', error);
      }
      this.$forceUpdate();
      this.drawSankeyDiagram1();
      this.drawSankeyDiagram2();
      if (!this.svgCreated){
          this.renderChart();
          this.addImage()
        }
      console.log("load done")
      
    },
  

    
  }
};
</script>


<style scoped>
#container {
  display: flex;
  height: 100vh;
  background-color: #f8f9fa; 
  overflow-y: auto; 
  margin-left: 0px;
}

body {
  background-color: #f2f2f2; /* 设置整个页面的背景色为灰色 */
}
#left-pane {

  overflow: hidden;
  background-color: #ffffff;
  min-width: 100px;
  width: 40%;
  /* border-right: 3px solid #dee2e6; 
  border-top: 3px solid #dee2e6; 
  border-bottom: 3px solid #dee2e6; 
  border-left: 3px solid #dee2e6; 
  box-shadow: 2px 0 5px rgba(0,0,0,0.1);  */
  padding-top: 20px; 
  padding-bottom: 20px; 
  padding-right: 20px; 
  padding-left: 40px;
  /* margin-right: 5px;  */
}

#right-pane {
  border-radius: 10px;
  flex-grow: 1;
  display: flex;
  flex-direction: column;
  
}

#top-pane {

  overflow: hidden;
  background-color: #ffffff;
  height: 70%;
  /* border-top: 3px solid #dee2e6; 
  border-right: 3px solid #dee2e6;  */
  /* margin-bottom: 5px; 设置与底部板块的间距 */
  border: 2px dashed #D3D3D3;
  
  /* box-shadow: 0 2px 5px rgba(0,0,0,0.1);  */
  padding: 20px; 
}

#bottom-pane {

 
 overflow: hidden;
 background-color: #ffffff;
 height: 30%;
 /* border-top: 3px solid #dee2e6; 
 border-bottom: 3px solid #dee2e6; 
 border-right: 3px solid #dee2e6; 


 box-shadow: 0 2px 5px rgba(0,0,0,0.1);  */
 padding: 20px; 
}





.container2 {
  margin-left: 200px auto;
  width: 100%;
}



.top-section {
  text-align: center;
  margin-bottom: 20px;
  margin-top:50px;
}

.concept-section {
  display: flex;
  justify-content: center;
}

.concept-display {
  display: flex;
  justify-content: center;
  margin-bottom: 20px;
}

.concept {
  margin-right: 20px;
}

.el-input__inner {
  border: 1px solid #dcdfe6;
}

.el-tabs__header {
  width: 800px;
}


::v-deep .row-selected {
  /* background-color: #4ee3d7 !important;  */
  /* background-color: #cce5f6 !important; */
  background-color: rgba(204, 229, 246, 0.5) !important;
 
}


.container3 {
  margin: 0px 0px 0px 0px;
  

}

.image-container {
  position: relative;
}

.table-container {
  height: 675px; 
  overflow-y: auto; 
}


.text_container{
  height: 950px; 
  overflow-y: auto;
}


.app{
  box-shadow: 0 2px 4px rgba(0, 0, 0, .12), 0 0 6px rgba(0, 0, 0, .04);

}

.app2{
  box-shadow: 0 2px 4px rgba(0, 0, 0, .12), 0 0 6px rgba(0, 0, 0, .04);
}




.enlarged-image-container {
  background-color: rgb(192, 47, 127);
  border: 4px solid rgb(37, 199, 214);
  position: absolute;
}

.enlarged-image-container img {
  margin: 0;
  padding: 0;
}

.enlarged-image-container button {
  font-size: 16px;
  font-weight: bold;
  width: 30px;
  height: 30px;
  border-radius: 50%;
  cursor: pointer;
}

/* 添加以下样式以设置网格线的颜色为灰色 */
.x.grid line,
.y.grid line {
  stroke: #44bd26;
}


.tabs-container {
  display: flex;
  justify-content: center; /* 在水平方向上居中 */
  align-items: center; /* 在垂直方向上居中 */
  height: 100%; /* 设置高度为父容器高度 */
}

/* 如果需要限制容器宽度，可以添加 max-width */
.tabs-container {
  max-width: 1500px; /* 设置最大宽度 */
  margin: 0 auto; /* 居中显示 */
}

/* 遮罩层样式 */
.mask {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background-color: rgba(0, 0, 0, 0.5); /* 半透明黑色 */
  z-index: 999; /* 设置为较高的 z-index，确保遮盖住其他元素 */
}

.centered-text {
  display: flex;
  justify-content: center;
  align-items: center;
  width: 100%;
  height: 100%;
  font-size: 7em; /* 调整文字大小 */
  text-align: center;
  margin-top: 30vh;
  margin-left: 4vh;
  color: #d3d3d3; /* 设置文字颜色为灰白色 */
}

::v-deep .el-tabs__nav-wrap::after {
    height: 0px;
  }
  /* ::v-deep .custom-select .el-input {
  font-size: 18px;
} */

::v-deep  .el-input {
  font-size: 18px;
}
::v-deep .custom-tab-pane .el-tabs 
{
  height: 950px;
}
::v-deep .custom-tab-pane .el-tabs__item
{
  font-size: 18px !important;;
}

::v-deep .custom-tab-pane .cell
{
  font-size: 18px !important;;
}

::v-deep .custom-tab-pane .el-tag
{
  font-size: 18px !important;;
}

</style>