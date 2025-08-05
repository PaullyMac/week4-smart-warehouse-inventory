import { GetServerSideProps } from 'next';
import { Line } from 'react-chartjs-2';
import {
  Chart as ChartJS, CategoryScale, LinearScale,
  PointElement, LineElement, Title, Tooltip, Legend,
} from 'chart.js';

ChartJS.register(CategoryScale, LinearScale, PointElement,
                 LineElement, Title, Tooltip, Legend);

type Row = {
  sku: string;
  quantity: number;
  last_scanned: string;
};

interface Props { data: Row[] }

export const getServerSideProps: GetServerSideProps = async () => {
  // call our Flask /inventory endpoint
  const res = await fetch(`${process.env.BACKEND_URL}/inventory`);
  const data: Row[] = await res.json();
  return { props: { data } };
};

const Dashboard = () => {
  return (
    <main className="p-8">
      <h1 className="text-2xl font-semibold mb-4">Live Metabase Dashboard</h1>
      <iframe
        src={process.env.METABASE_IFRAME_URL}
        frameBorder="0"
        width="100%"
        height="800px"
        className="rounded shadow"
      />
    </main>
  );
};

export default Dashboard;
