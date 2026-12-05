#ifndef SERVICE_DECORATOR_H
#define SERVICE_DECORATOR_H

#include <memory>

class Service {
public:
    virtual double getCost() const = 0;
    virtual ~Service() = default;
};

class BasicStay : public Service {
private:
    double price;

public:
    BasicStay(double price) : price(price) {}

    double getCost() const override {
        return price;
    }
};

class ExtraServiceDecorator : public Service {
protected:
    std::shared_ptr<Service> service;

public:
    ExtraServiceDecorator(std::shared_ptr<Service> service)
        : service(service) {}
};

class BreakfastDecorator : public ExtraServiceDecorator {
public:
    BreakfastDecorator(std::shared_ptr<Service> service)
        : ExtraServiceDecorator(service) {}

    double getCost() const override {
        return service->getCost() + 300;
    }
};

class ParkingDecorator : public ExtraServiceDecorator {
public:
    ParkingDecorator(std::shared_ptr<Service> service)
        : ExtraServiceDecorator(service) {}

    double getCost() const override {
        return service->getCost() + 200;
    }
};

class SpaDecorator : public ExtraServiceDecorator {
public:
    SpaDecorator(std::shared_ptr<Service> service)
        : ExtraServiceDecorator(service) {}

    double getCost() const override {
        return service->getCost() + 500;
    }
};

#endif
