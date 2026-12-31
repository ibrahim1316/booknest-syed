import { useEffect, useState } from "react";
import { apiRequest } from "../services/api";
import { useAuth } from "../context/AuthContext";
import Table from "./Table";
import Modal from "./Modal";
import FormField from "./FormField";

function ResourceManagement({ title, endpoint, fields}){
    const {user} = useAuth();
    const canManage = user?.role === "librarian";

    const [items,setItems] =useState([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState("");

    const [modalMode, setModalMode] = useState(null);
    const [selectedItem, setSelectedItem] = useState(null);

    const emptyForm = Object.fromEntries(
        fields.map(field => [field.name,""])
    );

    const [formData, setFormData] = useState(emptyForm);

    async function fetchItems(){
        try{
            setLoading(true);
            setError("");

            const data = await apiRequest(endpoint);
            setItems(data);
        } catch(err){
            setError(err.message);
        } finally {
            setLoading(false);
        }
    }

    useEffect(() => {
        fetchItems();
    },[endpoint]);

    function openCreateModal(){
        setFormData(emptyForm);
        setSelectedItem(null);
        setModalMode("create");
    }

    function openEditModal(item){
        setFormData(
            Object.fromEntries(
                fields.map(field => [
                    field.name,
                    item[field.name] ?? ""
                ])
            )
        );

        setSelectedItem(item);
        setModalMode("edit");
    }

    function openDeleteModal(item){
        setSelectedItem(item);
        setModalMode("delete");
    }

    async function handleConfirm(){
        try{
            setError("");

            if(modalMode === "create"){
                await apiRequest(endpoint, "POST", formData);
            }

            if(modalMode === "edit"){
                await apiRequest(
                    `${endpoint}${selectedItem.id}`,
                    "PATCH",
                    formData
                );
            }

            if(modalMode === "delete"){
                await apiRequest(
                    `${endpoint}${selectedItem.id}`,
                    "DELETE"
                );
            }

            setModalMode(null);
            setSelectedItem(null);

            await fetchItems();
        } catch(err){
            setError(err.message);
        }
    }

    const columns = [
        {key : "id", label: "ID"},
        ...fields.map(field => ({
            key: field.name,
            label: field.label
        }))
    ];

    if(canManage){
        columns.push({
            key: "actions",
            label: "Actions",
            render: item => (
                <>
                <button onClick={() => openEditModal(item)}>
                    Edit
                </button>

                <button onClick={() => openDeleteModal(item)}>
                    Delete
                </button>
                </>

            )
        });
    }

    if(loading) return <p>Loading {title.toLowerCase()}...</p>;

    return(
        <div>
            <h1>{title}</h1>

            {error && <p className="error-message">{error}</p>}

            {canManage && (
                <button onClick={openCreateModal}>
                    Add {title.slice(0,-1)}
                </button>
            )}

            {items.length === 0 ? (
                <p>No records available.</p>

            ):(
                <Table columns={columns} data={items}/>
            )}

            <Modal
                isOpen={modalMode !== null}
                title={
                    modalMode === "create"
                        ? `Add ${title.slice(0, -1)}`
                        : modalMode === "edit"
                        ? `Edit ${title.slice(0, -1)}`
                        : `Delete ${title.slice(0, -1)}`
                }
                onClose={() => setModalMode(null)}
                onConfirm={handleConfirm}
            >
                {modalMode === "delete" ? (
                    <p>
                        Are you sure you want to delete this record?
                    </p>
                ) : (
                    fields.map(field => (
                        <FormField
                            key={field.name}
                            label={field.label}
                            name={field.name}
                            value={formData[field.name]}
                            required={field.required}
                            onChange={e =>
                                setFormData(prev => ({
                                    ...prev,
                                    [field.name]: e.target.value
                                }))
                            }
                        />
                    ))
                )}
            </Modal>
        </div>
    );
}

export default ResourceManagement;