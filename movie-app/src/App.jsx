import { useState } from "react";
import { Table, Button, Input, Modal, Form, DatePicker, message } from "antd";
import axios from "axios";
import dayjs from "dayjs";
import * as XLSX from "xlsx";
import { saveAs } from "file-saver";

const { Search } = Input;

function App() {
  const [movies, setMovies] = useState([]);
  const [loading, setLoading] = useState(false);
  const [searchTitle, setSearchTitle] = useState("");
  const [isModalOpen, setIsModalOpen] = useState(false);
  const [editingMovie, setEditingMovie] = useState(null);
  const [form] = Form.useForm();

  const fetchMovies = async () => {
    setLoading(true);
    try {
      const res = await axios.get("http://localhost:5000/movies");
      setMovies(res.data);
    } catch (err) {
      message.error("Veriler alinamadi");
    } finally {
      setLoading(false);
    }
  };

  const handleSearch = async (value) => {
    try {
      const res = await axios.get(`http://localhost:5000/search?title=${value}`);
      setMovies(res.data);
    } catch (err) {
      message.error("Arama hatası");
    }
  };

  const handleAdd = () => {
    setEditingMovie(null);
    form.resetFields();
    setIsModalOpen(true);
  };

  const handleEdit = (record) => {
    setEditingMovie(record);
    form.setFieldsValue({ ...record, year: dayjs(`${record.year}`) });
    setIsModalOpen(true);
  };

  const handleExport = () => {
    const worksheet = XLSX.utils.json_to_sheet(movies);
    const workbook = XLSX.utils.book_new();
    XLSX.utils.book_append_sheet(workbook, worksheet, "Movies");
    const blob = new Blob([XLSX.write(workbook, { bookType: "xlsx", type: "array" })]);
    saveAs(blob, "movies.xlsx");
  };

  const handleSubmit = async () => {
    try {
      const values = await form.validateFields();
      const payload = {
        title: values.title,
        year: values.year.year(),
      };

      if (editingMovie) {
        await axios.put(`http://localhost:5000/movies/${editingMovie.id}`, payload);
        message.success("Film güncellendi");
      } else {
        await axios.post("http://localhost:5000/movies", payload);
        message.success("Film eklendi");
      }
      setIsModalOpen(false);
      fetchMovies();
    } catch (err) {
      message.error("Hata oluştu");
    }
  };

  const columns = [
    {
      title: "Film Adı",
      dataIndex: "title",
      key: "title",
    },
    {
      title: "Yıl",
      dataIndex: "year",
      key: "year",
    },
    {
      title: "İşlemler",
      render: (_, record) => (
        <Button onClick={() => handleEdit(record)} type="link">
          Güncelle
        </Button>
      ),
    },
  ];

  return (
    <div style={{ padding: 24 }}>
      <h1>Movie App</h1>
      <div style={{ marginBottom: 16, display: "flex", gap: 8 }}>
        <Search
          placeholder="Film ara..."
          enterButton
          onSearch={handleSearch}
          style={{ width: 300 }}
        />
        <Button onClick={fetchMovies}>Verileri Yükle</Button>
        <Button type="primary" onClick={handleAdd}>
          Film Ekle
        </Button>
        <Button onClick={handleExport}>Export</Button>
      </div>

      <Table
        rowKey="id"
        dataSource={movies}
        columns={columns}
        loading={loading}
      />

      <Modal
        open={isModalOpen}
        onCancel={() => setIsModalOpen(false)}
        onOk={handleSubmit}
        title={editingMovie ? "Filmi Güncelle" : "Yeni Film Ekle"}
      >
        <Form form={form} layout="vertical">
          <Form.Item
            name="title"
            label="Film Adı"
            rules={[{ required: true, message: "Film adı zorunlu" }]}
          >
            <Input />
          </Form.Item>
          <Form.Item
            name="year"
            label="Yıl"
            rules={[{ required: true, message: "Yıl zorunlu" }]}
          >
            <DatePicker picker="year" style={{ width: "100%" }} />
          </Form.Item>
        </Form>
      </Modal>
    </div>
  );
}

export default App;
