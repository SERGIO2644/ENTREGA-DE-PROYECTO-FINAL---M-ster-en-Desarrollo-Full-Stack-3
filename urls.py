function DashboardReact(){
  const [data,setData]=React.useState(null);
  React.useEffect(()=>{fetch('/api/resumen/').then(r=>r.json()).then(setData)},[]);
  if(!data) return <p>Cargando resumen...</p>;
  return <div><h3>Datos consumidos desde /api/resumen/</h3><p><strong>Riesgos por nivel:</strong></p><ul>{data.niveles_riesgo.map((n,idx)=><li key={idx}>{n.nivel}: {n.total}</li>)}</ul><p><strong>Incidencias por estado:</strong></p><ul>{data.incidencias.map((i,idx)=><li key={idx}>{i.estado}: {i.total}</li>)}</ul></div>;
}
ReactDOM.createRoot(document.getElementById('react-dashboard')).render(<DashboardReact/>);
