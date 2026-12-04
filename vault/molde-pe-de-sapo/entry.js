import * as THREE from 'three';
import {OrbitControls} from 'three/examples/jsm/controls/OrbitControls.js';
import {RoomEnvironment} from 'three/examples/jsm/environments/RoomEnvironment.js';
const pick=['WebGLRenderer','Scene','PerspectiveCamera','Mesh','BufferGeometry','BufferAttribute','MeshStandardMaterial','MeshPhysicalMaterial','MeshBasicMaterial','CanvasTexture','SRGBColorSpace','NoColorSpace','LatheGeometry','CylinderGeometry','SphereGeometry','TubeGeometry','CatmullRomCurve3','Vector3','Vector2','HemisphereLight','DirectionalLight','AmbientLight','Group','PlaneGeometry','DoubleSide','FrontSide','Color','PMREMGenerator','NeutralToneMapping','ACESFilmicToneMapping','RepeatWrapping','Clock','REVISION','ShadowMaterial','VSMShadowMap','PCFSoftShadowMap','QuadraticBezierCurve3','LineCurve3','CurvePath','CubicBezierCurve3','BoxGeometry','BackSide'];
const T={};pick.forEach(k=>T[k]=THREE[k]);T.OrbitControls=OrbitControls;T.RoomEnvironment=RoomEnvironment;
window.T3=T;
