
import React,{useState} from "react";
import axios from "axios";
export default function App(){
const [id,setId]=useState("");const [data,setData]=useState([]);
const getData=async()=>{
const res=await axios.post("http://localhost:8000/recommend",{patient_id:Number(id)});
setData(res.data.recommendations);}
return(<div>
<h1>Drug Recommender</h1>
<input onChange={e=>setId(e.target.value)} placeholder="Patient ID"/>
<button onClick={getData}>Get</button>
{data.map((d,i)=>(<div key={i}>{d.drug_id} - {d.score.toFixed(2)}</div>))}
</div>)}
