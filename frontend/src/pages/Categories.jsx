import ResourceManagement from "../components/ResourceManagement";

function Categories(){
    return(
        <ResourceManagement
            title="Categories"
            endpoint="/categories/"
            fields={[
                {
                    name:"name",
                    label: "Category Name",
                    required: true
                }
            ]}
        />
    );
}

export default Categories;